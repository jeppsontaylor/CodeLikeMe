#!/usr/bin/env python3
"""Audit generated DOCX files for brand, privacy, and OCAL safety gates."""

from __future__ import annotations

import argparse
import html
import re
import sys
import zipfile
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
DOCX_ROOT = PACKAGE_ROOT / "docx"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
OCAL_ARM_RE = re.compile(r"OCAL_ARM\s+RUN_FOREVER")


def discover_docx(root: Path) -> list[Path]:
    return sorted(root.rglob("*.docx"))


def xml_to_text(xml: str) -> str:
    text = re.sub(r"<[^>]+>", " ", xml)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text)


def docx_text(path: Path) -> str:
    chunks: list[str] = []
    with zipfile.ZipFile(path) as zf:
        for name in zf.namelist():
            if name.endswith(".xml") and (name.startswith("word/") or name.startswith("docProps/")):
                chunks.append(xml_to_text(zf.read(name).decode("utf-8", errors="ignore")))
    return "\n".join(chunks)


def has_logo(path: Path) -> bool:
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        if "word/media/veox_logo_full.png" not in names:
            return False
        rels = zf.read("word/_rels/document.xml.rels").decode("utf-8", errors="ignore")
        document = zf.read("word/document.xml").decode("utf-8", errors="ignore")
    return "media/veox_logo_full.png" in rels and 'r:embed="rId6"' in document


def audit_one(path: Path, *, require_logo: bool, no_pii: bool, no_ocal_arm: bool) -> list[str]:
    failures: list[str] = []
    rel = path.relative_to(PACKAGE_ROOT)
    if require_logo and not has_logo(path):
        failures.append(f"{rel}: missing embedded VEOX logo media/reference")
    text = docx_text(path)
    if no_pii:
        hits = sorted(set(EMAIL_RE.findall(text)))
        if hits:
            failures.append(f"{rel}: email-like PII found: {', '.join(hits[:5])}")
    if no_ocal_arm and OCAL_ARM_RE.search(text):
        failures.append(f"{rel}: live OCAL arm sentinel found")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit generated DOCX files.")
    parser.add_argument("--all", action="store_true", help="Audit every DOCX under docx/.")
    parser.add_argument("--source", type=Path, help="Single DOCX to audit.")
    parser.add_argument("--root", type=Path, default=DOCX_ROOT)
    parser.add_argument("--require-logo", action="store_true")
    parser.add_argument("--no-pii", action="store_true")
    parser.add_argument("--no-ocal-arm", action="store_true")
    args = parser.parse_args()

    if args.all:
        docs = discover_docx(args.root)
    elif args.source:
        docs = [args.source.resolve()]
    else:
        parser.error("Use --all or --source")

    failures: list[str] = []
    for doc in docs:
        failures.extend(
            audit_one(
                doc,
                require_logo=args.require_logo,
                no_pii=args.no_pii,
                no_ocal_arm=args.no_ocal_arm,
            )
        )

    if failures:
        for failure in failures:
            print(failure, file=sys.stderr)
        return 1

    print(f"audited {len(docs)} docx files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
