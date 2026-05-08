#!/usr/bin/env python3
"""Render generated DOCX files to PDFs and page PNGs for visual QA."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
DOCX_ROOT = PACKAGE_ROOT / "docx"
QA_ROOT = PACKAGE_ROOT / "docx_qa"


def discover_docx(root: Path) -> list[Path]:
    return sorted(root.rglob("*.docx"))


def run(cmd: list[str], *, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)


def render_one(docx_path: Path, out_dir: Path) -> tuple[Path, list[Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="docx-qa-") as tmp:
        tmp_path = Path(tmp)
        profile = tmp_path / "lo-profile"
        profile.mkdir(parents=True, exist_ok=True)
        env = os.environ.copy()
        env["HOME"] = str(profile)
        env["TMPDIR"] = "/private/tmp" if sys.platform == "darwin" else env.get("TMPDIR", tmp)
        convert = run(
            [
                "soffice",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(tmp_path),
                str(docx_path),
            ],
            env=env,
        )
        if convert.returncode != 0:
            raise RuntimeError(
                f"LibreOffice failed for {docx_path}\nSTDOUT:\n{convert.stdout}\nSTDERR:\n{convert.stderr}"
            )
        pdf_candidates = list(tmp_path.glob("*.pdf"))
        if not pdf_candidates:
            raise RuntimeError(f"LibreOffice produced no PDF for {docx_path}")
        pdf_tmp = pdf_candidates[0]
        pdf_out = out_dir / f"{docx_path.stem}.pdf"
        shutil.copy2(pdf_tmp, pdf_out)
        ppm_prefix = out_dir / "page"
        ppm = run(["pdftoppm", "-png", "-r", "110", str(pdf_tmp), str(ppm_prefix)])
        if ppm.returncode != 0:
            raise RuntimeError(f"pdftoppm failed for {docx_path}\n{ppm.stderr}")
        pages = sorted(out_dir.glob("page-*.png"))
        if not pages:
            raise RuntimeError(f"No PNG pages rendered for {docx_path}")
        return pdf_out, pages


def write_contact_sheets(pages: list[Path], out_root: Path, *, per_sheet: int = 24) -> list[Path]:
    if not pages:
        return []
    sheets: list[Path] = []
    thumb_w, thumb_h = 190, 246
    label_h = 34
    gap = 18
    cols = 4
    rows = per_sheet // cols
    sheet_w = cols * thumb_w + (cols + 1) * gap
    sheet_h = rows * (thumb_h + label_h) + (rows + 1) * gap

    for sheet_idx in range(0, len(pages), per_sheet):
        chunk = pages[sheet_idx : sheet_idx + per_sheet]
        canvas = Image.new("RGB", (sheet_w, sheet_h), "white")
        draw = ImageDraw.Draw(canvas)
        for idx, page in enumerate(chunk):
            row, col = divmod(idx, cols)
            x = gap + col * (thumb_w + gap)
            y = gap + row * (thumb_h + label_h + gap)
            with Image.open(page) as im:
                thumb = ImageOps.contain(im.convert("RGB"), (thumb_w, thumb_h))
            canvas.paste(thumb, (x + (thumb_w - thumb.width) // 2, y))
            label = str(page.relative_to(out_root))
            if len(label) > 38:
                label = "..." + label[-35:]
            draw.text((x, y + thumb_h + 4), label, fill=(55, 55, 55))
        sheet_path = out_root / f"contact_sheet_{len(sheets) + 1}.png"
        canvas.save(sheet_path)
        sheets.append(sheet_path)
    return sheets


def main() -> int:
    parser = argparse.ArgumentParser(description="Render DOCX outputs for QA.")
    parser.add_argument("--all", action="store_true", help="Render every DOCX in docx/.")
    parser.add_argument("--source", type=Path, help="Single DOCX to render.")
    parser.add_argument("--out-root", type=Path, default=QA_ROOT)
    parser.add_argument("--clean", action="store_true")
    args = parser.parse_args()

    if args.clean and args.out_root.exists():
        shutil.rmtree(args.out_root)

    if args.all:
        docs = discover_docx(DOCX_ROOT)
    elif args.source:
        docs = [args.source.resolve()]
    else:
        parser.error("Use --all or --source")

    rendered = 0
    all_pages: list[Path] = []
    for doc in docs:
        rel = doc.relative_to(DOCX_ROOT)
        out_dir = args.out_root / rel.with_suffix("")
        pdf, pages = render_one(doc, out_dir)
        print(f"rendered {doc.relative_to(PACKAGE_ROOT)} -> {pdf.relative_to(PACKAGE_ROOT)} ({len(pages)} pages)")
        all_pages.extend(pages)
        rendered += 1
    sheets = write_contact_sheets(all_pages, args.out_root)
    for sheet in sheets:
        print(f"contact sheet {sheet.relative_to(PACKAGE_ROOT)}")
    print(f"rendered {rendered} docx files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
