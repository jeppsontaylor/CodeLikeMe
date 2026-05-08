# VEOX Brand Assets README

## Vision

This folder makes the DOCX and PDF build reproducible. The curriculum package
should not depend on a logo file living in a desktop download folder, another
project, or a designer's local workspace. Future agents should treat this
folder as the package-local source of truth for VEOX-branded generated
documents.

## What This Folder Is

- A package-local copy of the VEOX logo assets used by the DOCX and PDF
  generation scripts.
- A stable input for `tools/docx/build_docx.py`.
- A narrow brand surface: monochrome VEOX identity, restrained document
  palette, and professional client handouts.

## What This Folder Is Not

- Not a complete VEOX brand guide.
- Not a place for speculative colors, slogans, claims, or decorative artwork.
- Not a generated-output folder.
- Not a replacement for official brand files if VEOX later provides updated
  source assets.

## Asset Sources

The implementation pass looked for `veox_logo_full.png` and
`veox_logo_whitebg.png` in `/Users/bentaylor/Desktop` and
`/Users/bentaylor/Downloads`. Those exact files were not present there.

Usable matching assets were found and copied from:

| Package Asset | Source Used |
| --- | --- |
| `veox_logo_full.png` | `/Users/bentaylor/Code/bridge/Branding_Assets/veox_logo_full.png` |
| `veox_logo_whitebg.png` | `/Users/bentaylor/Code/bridge/Branding_Assets/veox_logo_whitebg.png` |

## Usage Rules

- Use `veox_logo_full.png` for cover-page wordmarks and flagship handouts.
- Use `veox_logo_whitebg.png` only where a square mark is useful; do not force
  it into crowded headers.
- Keep generated DOCX files embedding copies under `word/media/`.
- Keep generated PDFs referencing the package-local path.
- Do not edit the PNGs in place. If the logo changes, replace the asset and
  record the source and date here.

## Future-Agent Guidance

If official brand files appear later in Desktop, Downloads, Drive, or a brand
repository, compare dimensions and visual quality before replacement. Preserve
the filenames expected by the tooling unless you also update
`tools/docx/docx_manifest.json`, `tools/docx/build_docx.py`, and the LaTeX
sources. After any asset change, regenerate DOCX/PDF artifacts and re-run the
logo audit and visual QA render.
