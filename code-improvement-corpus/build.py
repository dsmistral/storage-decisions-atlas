#!/usr/bin/env python3
"""build.py -- the Code Improvement Atlas build script.

Implements the FORMAT.md contract:
  - validate the manuscript layout (frontmatter, one H1, chapter numbering,
    asset references resolve, SVG standard, case IDs and DP IDs exist)
  - order chapters and (re)generate the per-volume _quarto.yml book projects
  - render each volume with Quarto to HTML
  - report every problem found; exit non-zero if validation failed

Usage:
  python build.py                 # validate, then render all volumes
  python build.py --check         # validate only (no Quarto needed)
  python build.py --volume python # only one volume
  python build.py --regenerate    # rewrite _quarto.yml even if present

No content transformation happens here: Quarto does the rendering.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORPUS = ROOT  # build.py lives at the corpus root
MANUSCRIPT = CORPUS / "manuscript"
SITE = CORPUS / "site"
DECISION_POINTS = CORPUS / "decision-points.md"
LEDGER = CORPUS / "LEDGER.md"

VOLUMES = ["python", "c", "cpp", "javascript", "html-css", "java", "rust", "decisions"]

CHAPTER_RE = re.compile(r"^(\d{2})-([a-z0-9-]+)\.md$")
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
ASSET_REF_RE = re.compile(r"!\[[^\]]*\]\((assets/[^)]+)\)")
CASE_ID_RE = re.compile(r"\b(?:PY|C|CPP|JS|WEB|JV|RS|DG)-\d{2}\b")
DP_ID_RE = re.compile(r"\bDP-(?:PY|C|CPP|JS|WEB|JV|RS)-\d+\b")
LANG_TAGGED_FENCE_RE = re.compile(r"^```(\w+)", re.MULTILINE)

PROBLEMS: list[str] = []


def problem(volume: str, rel: str, msg: str) -> None:
    PROBLEMS.append(f"[{volume}] {rel}: {msg}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_case_ids() -> set[str]:
    ids: set[str] = set()
    if LEDGER.exists():
        for match in CASE_ID_RE.finditer(read_text(LEDGER)):
            ids.add(match.group(0))
    return ids


def load_dp_ids() -> set[str]:
    ids: set[str] = set()
    if DECISION_POINTS.exists():
        for match in re.finditer(r"^### (DP-[A-Z]+-\d+):", read_text(DECISION_POINTS), re.MULTILINE):
            ids.add(match.group(1))
    return ids


def parse_frontmatter(text: str, volume: str, rel: str) -> dict | None:
    match = FRONTMATTER_RE.match(text)
    if not match:
        problem(volume, rel, "missing YAML frontmatter block")
        return None
    fm: dict = {}
    current_key = None
    for raw_line in match.group(1).splitlines():
        line = raw_line
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  ") and line.strip().startswith("-") and current_key:
            fm.setdefault(current_key, []).append(line.strip()[1:].strip())
            continue
        key_match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not key_match:
            problem(volume, rel, f"unparseable frontmatter line: {line.strip()!r}")
            continue
        key, value = key_match.group(1), key_match.group(2).strip()
        current_key = key
        if value:
            fm[key] = value.strip("'\"")
        else:
            fm[key] = []
    for required in ("title", "number"):
        if required not in fm or fm[required] == []:
            problem(volume, rel, f"frontmatter missing required key: {required}")
    return fm


def validate_chapter(path: Path, volume: str, rel: str, case_ids: set[str], dp_ids: set[str]) -> None:
    text = read_text(path)
    parse_frontmatter(text, volume, rel)
    body = FRONTMATTER_RE.sub("", text, count=1) if FRONTMATTER_RE.match(text) else text
    # fenced code blocks are literal text: strip them before heading checks
    body_no_code = re.sub(r"^\`\`\`.*?^\`\`\`", "", body, flags=re.MULTILINE | re.DOTALL)

    h1s = re.findall(r"^# (.+)$", body_no_code, re.MULTILINE)
    if len(h1s) != 1:
        problem(volume, rel, f"expected exactly one H1, found {len(h1s)}")
    for depth in (4, 5, 6):
        if re.search(r"^" + r"#" * depth + r" ", body_no_code, re.MULTILINE):
            problem(volume, rel, f"heading level {'#' * depth} is too deep (max ###)")
            break

    # code fences: every fence must carry a language tag
    fences = re.findall(r"^```(\S*)\s*$", body, re.MULTILINE)
    for i in range(0, len(fences) - 1, 2):
        if not fences[i]:
            problem(volume, rel, "code fence missing a language tag")

    # asset references resolve and SVGs meet the standard
    for asset in ASSET_REF_RE.findall(body):
        asset_path = path.parent / asset
        if not asset_path.exists():
            problem(volume, rel, f"asset reference does not resolve: {asset}")
        elif asset_path.suffix == ".svg":
            svg = read_text(asset_path)
            name = asset_path.name
            if "viewBox" not in svg:
                problem(volume, name, "SVG missing viewBox")
            if "<title" not in svg:
                problem(volume, name, "SVG missing <title> for accessibility")
            if "<desc" not in svg:
                problem(volume, name, "SVG missing <desc> for accessibility")
            if re.search(r"<script|<image|foreignObject", svg):
                problem(volume, name, "SVG contains scripts/rasters/foreignObject (not allowed)")

    # inline SVG is only allowed for tiny glyphs (<10 lines)
    for inline in re.findall(r"<svg[\s\S]*?</svg>", body):
        if inline.count("\n") >= 10:
            problem(volume, rel, "inline SVG of 10+ lines must be an assets/ file instead")

    # case IDs must exist in the ledger
    for case_id in CASE_ID_RE.findall(body):
        if case_id not in case_ids:
            problem(volume, rel, f"case ID {case_id} not found in LEDGER.md")

    # DP labels must exist in the inventory
    for dp_id in DP_ID_RE.findall(body):
        if dp_id not in dp_ids:
            problem(volume, rel, f"decision point {dp_id} not found in decision-points.md")


def validate_volume(volume: Path, case_ids: set[str], dp_ids: set[str]) -> list[dict]:
    """Validate one volume directory; return ordered chapter info."""
    name = volume.name
    ordered: list[dict] = []
    files = sorted(p for p in volume.iterdir() if p.is_file() and p.suffix == ".md")

    if not any(p.name == "00-front-matter.md" for p in files):
        problem(name, volume.name + "/", "missing 00-front-matter.md")

    expected_number = 1
    seen_numbers: list[int] = []
    for p in files:
        rel = p.relative_to(MANUSCRIPT).as_posix()
        if p.name == "00-front-matter.md":
            text = read_text(p)
            parse_frontmatter(text, name, rel)
            continue
        match = CHAPTER_RE.match(p.name)
        if not match:
            problem(name, rel, "chapter filename must be NN-slug.md (zero-padded, lowercase-dashes)")
            continue
        number = int(match.group(1))
        seen_numbers.append(number)
        if number != expected_number:
            problem(name, rel, f"chapter number {number} out of order (expected {expected_number})")
        expected_number = number + 1
        fm = parse_frontmatter(read_text(p), name, rel)
        if fm and "number" in fm and str(fm.get("number")) != str(number):
            problem(name, rel, f"frontmatter number {fm.get('number')} disagrees with filename prefix {number}")
        validate_chapter(p, name, rel, case_ids, dp_ids)
        ordered.append({"number": number, "slug": match.group(2), "file": p.name,
                        "title": (fm or {}).get("title", match.group(2))})

    if seen_numbers and seen_numbers[0] != 1:
        problem(name, seen_numbers[0] and f"{seen_numbers[0]:02d}-*.md", "chapters must start at 01")

    assets = volume / "assets"
    if assets.exists():
        for svg in assets.glob("*.svg"):
            if not re.match(r"^fig-\d{2}-[a-z0-9-]+\.svg$", svg.name):
                problem(name, f"assets/{svg.name}", "asset filename must be fig-NN-slug.svg")

    return ordered


def write_quarto_yml(volume: Path, ordered: list[dict], regenerate: bool) -> None:
    """Generate the per-volume _quarto.yml book project if absent (or forced)."""
    yml = volume / "_quarto.yml"
    if yml.exists() and not regenerate:
        return
    title = {
        "python": "The Python Volume", "c": "The C Volume", "cpp": "The C++ Volume",
        "javascript": "The JavaScript Volume", "html-css": "The HTML/CSS Volume",
        "java": "The Java Volume", "rust": "The Rust Volume",
        "decisions": "Cross-Cutting Decisions",
    }.get(volume.name, volume.name)
    chapters = ["index.qmd" if (volume / "index.qmd").exists() else "00-front-matter.md"]
    chapters += [c["file"] for c in ordered]
    lines = [
        "project:",
        '  type: book',
        "",
        "book:",
        f'  title: "{title}"',
        "  chapters:",
    ]
    lines += [f"    - {ch}" for ch in chapters]
    lines += [
        "",
        "format:",
        "  html:",
        '    theme: cosmo',
        "  pdf:",
        "    documentclass: book",
        "",
    ]
    yml.write_text("\n".join(lines), encoding="utf-8")


def render_volume(volume: Path, quarto: str) -> bool:
    out = SITE / volume.name
    cmd = [quarto, "render", str(volume), "--to", "html", "--output-dir", str(out)]
    print(f":: rendering {volume.name} -> {out}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f":: Quarto failed for {volume.name}:", file=sys.stderr)
        print(result.stdout, file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        return False
    print(f":: done: {volume.name}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and build the Atlas volumes.")
    parser.add_argument("--check", action="store_true", help="validate only, do not render")
    parser.add_argument("--volume", choices=VOLUMES, help="build a single volume")
    parser.add_argument("--regenerate", action="store_true", help="rewrite _quarto.yml files")
    parser.add_argument("--quarto", default="quarto", help="quarto executable")
    args = parser.parse_args()

    if not MANUSCRIPT.exists():
        print(f"no manuscript/ directory at {MANUSCRIPT}", file=sys.stderr)
        return 2

    case_ids = load_case_ids()
    dp_ids = load_dp_ids()
    if not case_ids:
        print("warning: LEDGER.md yielded no case IDs", file=sys.stderr)
    if not dp_ids:
        print("warning: decision-points.md yielded no DP IDs", file=sys.stderr)

    selected = [args.volume] if args.volume else VOLUMES
    volumes_present: list[Path] = []
    for name in selected:
        vdir = MANUSCRIPT / name
        if not vdir.exists():
            problem(name, name + "/", "volume directory missing under manuscript/")
            continue
        volumes_present.append(vdir)
        ordered = validate_volume(vdir, case_ids, dp_ids)
        write_quarto_yml(vdir, ordered, args.regenerate)

    if PROBLEMS:
        print(f"\n{len(PROBLEMS)} problem(s) found:")
        for p in PROBLEMS:
            print("  -", p)
        return 1
    print("layout validation: OK")

    if args.check:
        return 0

    quarto_path = shutil.which(args.quarto)
    if quarto_path is None:
        print(f"Quarto executable {args.quarto!r} not found; validated only.", file=sys.stderr)
        return 0

    ok = all(render_volume(v, quarto_path) for v in volumes_present)
    if ok:
        print(f"build complete -> {SITE}/ (per-volume HTML, mirroring the markdown tree)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
