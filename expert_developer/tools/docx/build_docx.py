#!/usr/bin/env python3
"""Build VEOX-branded DOCX files from package Markdown sources.

This is intentionally dependency-light and writes direct OOXML. It implements
the Markdown subset used by the curriculum package and keeps generated Word
artifacts reproducible from source Markdown, package-local brand assets, and
``docx_manifest.json``.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
CP_NS = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC_NS = "http://purl.org/dc/elements/1.1/"
DCTERMS_NS = "http://purl.org/dc/terms/"
DCTYPE_NS = "http://purl.org/dc/dcmitype/"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT_ROOT = PACKAGE_ROOT / "docx"
DEFAULT_MANIFEST = PACKAGE_ROOT / "tools" / "docx" / "docx_manifest.json"
BRAND_ROOT = PACKAGE_ROOT / "assets" / "brand"
FULL_LOGO = BRAND_ROOT / "veox_logo_full.png"


@dataclass(frozen=True)
class Profile:
    name: str
    body_sz: int
    body_line: int
    body_after: int
    margin: int
    table_width: int
    table_sz: int
    title_sz: int
    h1_sz: int
    h2_sz: int
    h3_sz: int
    cover: bool
    compact: bool = False


PROFILES: dict[str, Profile] = {
    "flagship_handout": Profile("flagship_handout", 21, 286, 120, 936, 9360, 18, 36, 30, 25, 22, True),
    "executive_brief": Profile("executive_brief", 21, 276, 110, 936, 9360, 18, 34, 28, 24, 21, True),
    "operator_workbook": Profile("operator_workbook", 20, 270, 95, 864, 9600, 17, 30, 25, 22, 20, False),
    "internal_receipt": Profile("internal_receipt", 20, 266, 90, 936, 9360, 17, 28, 24, 21, 19, False),
    "legal_sow": Profile("legal_sow", 16, 205, 34, 540, 10440, 14, 24, 18, 16, 15, False, True),
}


@dataclass(frozen=True)
class DocMeta:
    source: Path
    title: str
    subtitle: str
    audience: str
    profile: Profile


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def attr_esc(text: str) -> str:
    return html.escape(text, quote=True)


def clean_text(text: str) -> str:
    replacements = {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u00a0": " ",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


def markdown_links_to_text(text: str) -> str:
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)


INLINE_RE = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*)")


def run_xml(
    text: str,
    *,
    bold: bool = False,
    italic: bool = False,
    code: bool = False,
    color: str | None = None,
    size: int | None = None,
) -> str:
    if text == "":
        return ""
    props: list[str] = []
    if bold:
        props.append("<w:b/>")
    if italic:
        props.append("<w:i/>")
    if code:
        props.append('<w:rStyle w:val="InlineCode"/>')
    if color:
        props.append(f'<w:color w:val="{color}"/>')
    if size:
        props.append(f'<w:sz w:val="{size}"/>')
    rpr = f"<w:rPr>{''.join(props)}</w:rPr>" if props else ""
    preserve = ' xml:space="preserve"' if text[:1].isspace() or text[-1:].isspace() else ""
    return f"<w:r>{rpr}<w:t{preserve}>{esc(text)}</w:t></w:r>"


def inline_runs(text: str) -> str:
    text = clean_text(markdown_links_to_text(text)).replace("\\", "")
    runs: list[str] = []
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("`") and part.endswith("`"):
            runs.append(run_xml(part[1:-1], code=True))
        elif part.startswith("**") and part.endswith("**"):
            runs.append(run_xml(part[2:-2], bold=True))
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            runs.append(run_xml(part[1:-1], italic=True))
        else:
            runs.append(run_xml(part))
    return "".join(runs)


def p_xml(
    text: str = "",
    *,
    style: str | None = None,
    num_id: int | None = None,
    ilvl: int = 0,
    shading: str | None = None,
    before: int | None = None,
    after: int | None = None,
    align: str | None = None,
    keep_next: bool = False,
    page_break_before: bool = False,
    raw_runs: str | None = None,
) -> str:
    props: list[str] = []
    if style:
        props.append(f'<w:pStyle w:val="{style}"/>')
    if num_id is not None:
        props.append(f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="{num_id}"/></w:numPr>')
    spacing: list[str] = []
    if before is not None:
        spacing.append(f'w:before="{before}"')
    if after is not None:
        spacing.append(f'w:after="{after}"')
    if spacing:
        props.append(f"<w:spacing {' '.join(spacing)}/>")
    if shading:
        props.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{shading}"/>')
    if align:
        props.append(f'<w:jc w:val="{align}"/>')
    if keep_next:
        props.append("<w:keepNext/>")
    if page_break_before:
        props.append("<w:pageBreakBefore/>")
    ppr = f"<w:pPr>{''.join(props)}</w:pPr>" if props else ""
    runs = raw_runs if raw_runs is not None else inline_runs(text)
    return f"<w:p>{ppr}{runs}</w:p>"


def page_break_xml() -> str:
    return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'


def strip_markdown_for_width(text: str) -> str:
    text = markdown_links_to_text(text)
    text = text.replace("**", "").replace("*", "").replace("`", "")
    return clean_text(text)


def table_xml(rows: list[list[str]], profile: Profile) -> str:
    if not rows:
        return ""
    cols = max(len(r) for r in rows)
    normalized = [r + [""] * (cols - len(r)) for r in rows]
    weights = []
    for idx in range(cols):
        max_len = max(len(strip_markdown_for_width(r[idx])) for r in normalized)
        weights.append(max(8, min(max_len, 46)))
    weight_sum = sum(weights) or cols
    widths = [max(760, int(profile.table_width * w / weight_sum)) for w in weights]
    scale = profile.table_width / sum(widths)
    widths = [int(w * scale) for w in widths]
    widths[-1] += profile.table_width - sum(widths)

    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    parts = [
        "<w:tbl>",
        "<w:tblPr>",
        '<w:tblStyle w:val="PackageTable"/>',
        f'<w:tblW w:w="{profile.table_width}" w:type="dxa"/>',
        '<w:tblInd w:w="120" w:type="dxa"/>',
        '<w:tblLayout w:type="fixed"/>',
        '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/>',
        "</w:tblPr>",
        f"<w:tblGrid>{grid}</w:tblGrid>",
    ]
    for ridx, row in enumerate(normalized):
        parts.append("<w:tr>")
        if ridx == 0:
            parts.append("<w:trPr><w:tblHeader/></w:trPr>")
        for cidx, cell in enumerate(row):
            fill = "111111" if ridx == 0 else "FFFFFF"
            parts.append("<w:tc>")
            parts.append(
                f'<w:tcPr><w:tcW w:w="{widths[cidx]}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
                '<w:vAlign w:val="center"/>'
                '<w:tcMar><w:top w:w="110" w:type="dxa"/><w:left w:w="140" w:type="dxa"/>'
                '<w:bottom w:w="110" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tcMar>'
                "</w:tcPr>"
            )
            style = "TableHeader" if ridx == 0 else "TableBody"
            parts.append(p_xml(cell.strip(), style=style, after=0))
            parts.append("</w:tc>")
        parts.append("</w:tr>")
    parts.append("</w:tbl>")
    parts.append(p_xml("", after=110 if not profile.compact else 34))
    return "".join(parts)


def is_table_separator(line: str) -> bool:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return False
    cells = [c.strip() for c in stripped.strip("|").split("|")]
    return all(re.fullmatch(r":?-{3,}:?", c or "") for c in cells)


def split_table_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


class ParseState:
    def __init__(self) -> None:
        self.body: list[str] = []
        self.paragraph: list[str] = []

    def flush_paragraph(self, profile: Profile) -> None:
        if self.paragraph:
            text = " ".join(part.strip() for part in self.paragraph if part.strip())
            self.body.append(p_xml(text, style="Normal", after=profile.body_after))
            self.paragraph.clear()


def parse_markdown(md: str, meta: DocMeta) -> str:
    lines = md.splitlines()
    state = ParseState()
    i = 0
    in_code = False
    code_lines: list[str] = []
    profile = meta.profile

    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if stripped.startswith("```"):
            if in_code:
                state.flush_paragraph(profile)
                if code_lines:
                    for code_line in code_lines:
                        state.body.append(
                            p_xml(
                                code_line if code_line else " ",
                                style="CodeBlock",
                                shading="F5F5F4",
                                after=0,
                                raw_runs=run_xml(code_line if code_line else " ", code=True),
                            )
                        )
                    state.body.append(p_xml("", after=70 if not profile.compact else 24))
                code_lines.clear()
                in_code = False
            else:
                state.flush_paragraph(profile)
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(clean_text(line))
            i += 1
            continue

        if not stripped:
            state.flush_paragraph(profile)
            i += 1
            continue

        if stripped.lower() in {"<!-- pagebreak -->", "<!-- page break -->"}:
            state.flush_paragraph(profile)
            state.body.append(page_break_xml())
            i += 1
            continue

        if stripped == "---":
            state.flush_paragraph(profile)
            state.body.append(p_xml("", style="Rule", after=80 if not profile.compact else 20))
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and is_table_separator(lines[i + 1]):
            state.flush_paragraph(profile)
            rows = [split_table_row(stripped)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i]))
                i += 1
            state.body.append(table_xml(rows, profile))
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if heading:
            state.flush_paragraph(profile)
            level = min(len(heading.group(1)), 3)
            text = heading.group(2).strip()
            style = f"Heading{level}"
            state.body.append(p_xml(text, style=style, keep_next=True))
            i += 1
            continue

        bullet = re.match(r"^\s*[-*]\s+(.+)$", line)
        if bullet:
            state.flush_paragraph(profile)
            state.body.append(p_xml(bullet.group(1), style="ListParagraph", num_id=1, after=55 if not profile.compact else 18))
            i += 1
            continue

        numbered = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if numbered:
            state.flush_paragraph(profile)
            state.body.append(p_xml(numbered.group(1), style="ListParagraph", num_id=2, after=55 if not profile.compact else 18))
            i += 1
            continue

        quote = re.match(r"^>\s*(.+)$", stripped)
        if quote:
            state.flush_paragraph(profile)
            state.body.append(p_xml(quote.group(1), style="Quote"))
            i += 1
            continue

        state.paragraph.append(stripped)
        i += 1

    state.flush_paragraph(profile)
    return "\n".join(state.body)


def image_run(rel_id: str, *, width_in: float, height_in: float, name: str, descr: str, doc_id: int = 1) -> str:
    cx = int(width_in * 914400)
    cy = int(height_in * 914400)
    return f"""
<w:r>
  <w:drawing>
    <wp:inline distT="0" distB="0" distL="0" distR="0">
      <wp:extent cx="{cx}" cy="{cy}"/>
      <wp:effectExtent l="0" t="0" r="0" b="0"/>
      <wp:docPr id="{doc_id}" name="{attr_esc(name)}" descr="{attr_esc(descr)}"/>
      <wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>
      <a:graphic>
        <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
          <pic:pic>
            <pic:nvPicPr>
              <pic:cNvPr id="0" name="{attr_esc(name)}"/>
              <pic:cNvPicPr/>
            </pic:nvPicPr>
            <pic:blipFill>
              <a:blip r:embed="{rel_id}"/>
              <a:stretch><a:fillRect/></a:stretch>
            </pic:blipFill>
            <pic:spPr>
              <a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>
              <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
            </pic:spPr>
          </pic:pic>
        </a:graphicData>
      </a:graphic>
    </wp:inline>
  </w:drawing>
</w:r>"""


def logo_paragraph(width_in: float, *, align: str = "left", after: int = 120, doc_id: int = 1) -> str:
    height = width_in * 301 / 1220
    return p_xml(
        style="Logo",
        align=align,
        after=after,
        raw_runs=image_run("rId6", width_in=width_in, height_in=height, name="veox_logo_full.png", descr="VEOX wordmark", doc_id=doc_id),
    )


def metadata_table(meta: DocMeta) -> str:
    rows = [
        ["Audience", meta.audience],
        ["Format", "VEOX-branded digital handout"],
        ["Generated", "2026-05-08 package build"],
    ]
    return table_xml(rows, meta.profile)


def front_matter(meta: DocMeta) -> str:
    profile = meta.profile
    parts: list[str] = []
    if profile.name == "legal_sow":
        parts.append(logo_paragraph(1.45, align="left", after=28))
        parts.append(p_xml(meta.title, style="Title", after=18))
        parts.append(p_xml(meta.subtitle, style="Subtitle", after=28))
        return "\n".join(parts)

    if profile.cover:
        parts.append(p_xml("VEOX Training Package", style="Kicker", align="center", after=220))
        parts.append(logo_paragraph(2.55, align="center", after=360))
        parts.append(p_xml(meta.title, style="CoverTitle", align="center", after=80))
        if meta.subtitle:
            parts.append(p_xml(meta.subtitle, style="CoverSubtitle", align="center", after=180))
        parts.append(p_xml(f"Audience: {meta.audience}", style="CoverMeta", align="center", after=90))
        parts.append(p_xml("Agent-first speed with proof, reviewability, security, and release discipline.", style="CoverMeta", align="center", after=260))
        parts.append(page_break_xml())
        return "\n".join(parts)

    parts.append(logo_paragraph(1.65, align="left", after=70))
    parts.append(p_xml(meta.title, style="Title", after=36))
    if meta.subtitle:
        parts.append(p_xml(meta.subtitle, style="Subtitle", after=60))
    parts.append(p_xml(f"Audience: {meta.audience}", style="SmallMeta", after=90))
    return "\n".join(parts)


def content_types_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
  <Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>"""


def rels_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>"""


def document_rels_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>
  <Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>
  <Relationship Id="rId6" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/veox_logo_full.png"/>
</Relationships>"""


def styles_xml(profile: Profile) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="{W_NS}">
  <w:docDefaults>
    <w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="{profile.body_sz}"/><w:color w:val="111111"/></w:rPr></w:rPrDefault>
    <w:pPrDefault><w:pPr><w:spacing w:after="{profile.body_after}" w:line="{profile.body_line}" w:lineRule="auto"/></w:pPr></w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/><w:qFormat/>
    <w:pPr><w:spacing w:after="{profile.body_after}" w:line="{profile.body_line}" w:lineRule="auto"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="111111"/><w:sz w:val="{profile.body_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Logo">
    <w:name w:val="Logo"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="80"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Kicker">
    <w:name w:val="Kicker"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="120"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:caps/><w:color w:val="6B7280"/><w:sz w:val="20"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="CoverTitle">
    <w:name w:val="Cover Title"/><w:basedOn w:val="Normal"/><w:qFormat/>
    <w:pPr><w:spacing w:before="0" w:after="120"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="080808"/><w:sz w:val="44"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="CoverSubtitle">
    <w:name w:val="Cover Subtitle"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="140"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="343434"/><w:sz w:val="24"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="CoverMeta">
    <w:name w:val="Cover Meta"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="80"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="5B5E66"/><w:sz w:val="18"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Title">
    <w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:qFormat/>
    <w:pPr><w:spacing w:before="0" w:after="120"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="080808"/><w:sz w:val="{profile.title_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Subtitle">
    <w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="110"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="4B5563"/><w:sz w:val="{max(profile.body_sz + 2, 18)}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="SmallMeta">
    <w:name w:val="Small Meta"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="90"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="6B7280"/><w:sz w:val="{max(profile.body_sz - 2, 14)}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
    <w:pPr><w:keepNext/><w:spacing w:before="{90 if profile.compact else 210}" w:after="{38 if profile.compact else 90}"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="080808"/><w:sz w:val="{profile.h1_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
    <w:pPr><w:keepNext/><w:spacing w:before="{70 if profile.compact else 170}" w:after="{30 if profile.compact else 76}"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="252525"/><w:sz w:val="{profile.h2_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/>
    <w:pPr><w:keepNext/><w:spacing w:before="{54 if profile.compact else 125}" w:after="{24 if profile.compact else 60}"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:b/><w:color w:val="3F3F46"/><w:sz w:val="{profile.h3_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="ListParagraph">
    <w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:qFormat/>
    <w:pPr><w:spacing w:after="{18 if profile.compact else 55}" w:line="{profile.body_line}" w:lineRule="auto"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Quote">
    <w:name w:val="Quote"/><w:basedOn w:val="Normal"/><w:qFormat/>
    <w:pPr><w:ind w:left="360"/><w:spacing w:before="70" w:after="100"/><w:shd w:val="clear" w:color="auto" w:fill="F5F5F4"/></w:pPr>
    <w:rPr><w:i/><w:color w:val="3F3F46"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Rule">
    <w:name w:val="Rule"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="1" w:color="111111"/></w:pBdr><w:spacing w:before="0" w:after="80"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="CodeBlock">
    <w:name w:val="Code Block"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:color w:val="111111"/><w:sz w:val="{max(profile.body_sz - 2, 14)}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TableHeader">
    <w:name w:val="Table Header"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:after="0" w:line="{max(profile.body_line - 20, 190)}" w:lineRule="auto"/></w:pPr>
    <w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="{profile.table_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TableBody">
    <w:name w:val="Table Body"/><w:basedOn w:val="Normal"/>
    <w:pPr><w:spacing w:after="0" w:line="{max(profile.body_line - 20, 190)}" w:lineRule="auto"/></w:pPr>
    <w:rPr><w:color w:val="111111"/><w:sz w:val="{profile.table_sz}"/></w:rPr>
  </w:style>
  <w:style w:type="character" w:styleId="InlineCode">
    <w:name w:val="Inline Code"/><w:basedOn w:val="DefaultParagraphFont"/>
    <w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:color w:val="111111"/><w:sz w:val="{max(profile.body_sz - 1, 14)}"/></w:rPr>
  </w:style>
  <w:style w:type="table" w:styleId="PackageTable">
    <w:name w:val="Package Table"/>
    <w:tblPr>
      <w:tblBorders>
        <w:top w:val="single" w:sz="4" w:space="0" w:color="C9C9C9"/>
        <w:left w:val="single" w:sz="4" w:space="0" w:color="C9C9C9"/>
        <w:bottom w:val="single" w:sz="4" w:space="0" w:color="C9C9C9"/>
        <w:right w:val="single" w:sz="4" w:space="0" w:color="C9C9C9"/>
        <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E4E4E7"/>
        <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E4E4E7"/>
      </w:tblBorders>
      <w:tblCellMar><w:top w:w="110" w:type="dxa"/><w:left w:w="140" w:type="dxa"/><w:bottom w:w="110" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tblCellMar>
    </w:tblPr>
  </w:style>
</w:styles>"""


def numbering_xml() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="{W_NS}">
  <w:abstractNum w:abstractNumId="1">
    <w:multiLevelType w:val="singleLevel"/>
    <w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="520" w:hanging="260"/></w:pPr></w:lvl>
  </w:abstractNum>
  <w:abstractNum w:abstractNumId="2">
    <w:multiLevelType w:val="singleLevel"/>
    <w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="560" w:hanging="300"/></w:pPr></w:lvl>
  </w:abstractNum>
  <w:num w:numId="1"><w:abstractNumId w:val="1"/></w:num>
  <w:num w:numId="2"><w:abstractNumId w:val="2"/></w:num>
</w:numbering>"""


def settings_xml() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="{W_NS}">
  <w:zoom w:percent="100"/>
  <w:defaultTabStop w:val="720"/>
  <w:evenAndOddHeaders w:val="0"/>
</w:settings>"""


def core_xml(meta: DocMeta) -> str:
    now = dt.datetime.now(dt.UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="{CP_NS}" xmlns:dc="{DC_NS}" xmlns:dcterms="{DCTERMS_NS}" xmlns:dcmitype="{DCTYPE_NS}" xmlns:xsi="{XSI_NS}">
  <dc:title>{esc(meta.title)}</dc:title>
  <dc:subject>{esc(meta.subtitle)}</dc:subject>
  <dc:creator>VEOX / CodeLikeMe DOCX Tools</dc:creator>
  <cp:lastModifiedBy>VEOX / CodeLikeMe DOCX Tools</cp:lastModifiedBy>
  <cp:keywords>VEOX; agent-first engineering; evidence-carrying velocity</cp:keywords>
  <dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified>
</cp:coreProperties>"""


def app_xml() -> str:
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>VEOX DOCX Tools</Application>
</Properties>"""


def header_xml(meta: DocMeta) -> str:
    left = "VEOX"
    right = meta.title
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="{W_NS}" xmlns:r="{R_NS}">
  <w:p>
    <w:pPr><w:pStyle w:val="SmallMeta"/><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="E4E4E7"/></w:pBdr></w:pPr>
    {run_xml(left, bold=True, color="111111", size=16)}
    {run_xml(" | ", color="9CA3AF", size=16)}
    {run_xml(right, color="6B7280", size=16)}
  </w:p>
</w:hdr>"""


def footer_xml() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="{W_NS}" xmlns:r="{R_NS}">
  <w:p>
    <w:pPr><w:pStyle w:val="SmallMeta"/><w:jc w:val="center"/></w:pPr>
    {run_xml("VEOX | Page ", color="6B7280", size=16)}
    <w:r><w:rPr><w:color w:val="6B7280"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>
    <w:r><w:rPr><w:color w:val="6B7280"/><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
    <w:r><w:rPr><w:color w:val="6B7280"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>
  </w:p>
</w:ftr>"""


def document_xml(body_xml: str, meta: DocMeta) -> str:
    profile = meta.profile
    sect = (
        "<w:sectPr>"
        '<w:headerReference w:type="default" r:id="rId4"/>'
        '<w:footerReference w:type="default" r:id="rId5"/>'
        '<w:pgSz w:w="12240" w:h="15840"/>'
        f'<w:pgMar w:top="{profile.margin}" w:right="{profile.margin}" w:bottom="{profile.margin}" w:left="{profile.margin}" w:header="360" w:footer="360" w:gutter="0"/>'
        '<w:cols w:space="720"/>'
        '<w:docGrid w:linePitch="360"/>'
        "</w:sectPr>"
    )
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}" xmlns:wp="{WP_NS}" xmlns:a="{A_NS}" xmlns:pic="{PIC_NS}">
  <w:body>
    {body_xml}
    {sect}
  </w:body>
</w:document>"""


def title_from_path(path: Path) -> str:
    text = path.stem
    if text.lower() == "readme":
        parent = path.parent.name
        text = f"{parent} README" if parent != "." else "README"
    text = text.replace("_", " ").replace("-", " ")
    return " ".join(word.capitalize() if word.islower() else word for word in text.split())


def load_manifest(path: Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    return raw.get("documents", {})


def meta_for(source: Path, manifest: dict[str, dict[str, str]]) -> DocMeta:
    rel = source.relative_to(PACKAGE_ROOT).as_posix()
    item = manifest.get(rel, {})
    profile_name = item.get("profile", infer_profile(source))
    if profile_name not in PROFILES:
        raise SystemExit(f"Unknown DOCX profile {profile_name!r} for {rel}")
    return DocMeta(
        source=source,
        title=item.get("title") or title_from_path(source.relative_to(PACKAGE_ROOT)),
        subtitle=item.get("subtitle", ""),
        audience=item.get("audience", "Internal package user"),
        profile=PROFILES[profile_name],
    )


def infer_profile(source: Path) -> str:
    rel = source.relative_to(PACKAGE_ROOT)
    if source.stem == "statement_of_work_agent_first_training":
        return "legal_sow"
    if rel.parts and rel.parts[0] in {"labs", "templates"}:
        return "operator_workbook"
    if rel.parts and rel.parts[0] in {"receipts", "survey", "tools", "assets"}:
        return "internal_receipt"
    if source.stem in {"executive_sprint_3hr", "what_executives_need_to_know"}:
        return "executive_brief"
    return "flagship_handout"


def write_docx(source: Path, target: Path, manifest: dict[str, dict[str, str]], *, brand: str) -> None:
    if brand != "veox":
        raise SystemExit("Only --brand veox is currently supported")
    if not FULL_LOGO.exists():
        raise SystemExit(f"Missing VEOX logo asset: {FULL_LOGO}")
    meta = meta_for(source, manifest)
    md = source.read_text(encoding="utf-8")
    body = "\n".join([front_matter(meta), parse_markdown(md, meta)])
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml())
        zf.writestr("_rels/.rels", rels_xml())
        zf.writestr("word/_rels/document.xml.rels", document_rels_xml())
        zf.writestr("word/document.xml", document_xml(body, meta))
        zf.writestr("word/styles.xml", styles_xml(meta.profile))
        zf.writestr("word/numbering.xml", numbering_xml())
        zf.writestr("word/settings.xml", settings_xml())
        zf.writestr("word/header1.xml", header_xml(meta))
        zf.writestr("word/footer1.xml", footer_xml())
        zf.writestr("word/media/veox_logo_full.png", FULL_LOGO.read_bytes())
        zf.writestr("docProps/core.xml", core_xml(meta))
        zf.writestr("docProps/app.xml", app_xml())


def discover_markdown(root: Path) -> list[Path]:
    excluded_dirs = {"build", "docx", "docx_qa", ".git"}
    docs: list[Path] = []
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        if rel.parts and rel.parts[0] in excluded_dirs:
            continue
        docs.append(path)
    return sorted(docs)


def target_for(source: Path, out_root: Path) -> Path:
    rel = source.relative_to(PACKAGE_ROOT)
    return out_root / rel.with_suffix(".docx")


def warn_unmanifested(sources: Iterable[Path], manifest: dict[str, dict[str, str]]) -> None:
    known = set(manifest)
    for source in sources:
        rel = source.relative_to(PACKAGE_ROOT).as_posix()
        if rel not in known:
            print(f"warning: {rel} is not in docx_manifest.json; inferred metadata")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build VEOX-branded DOCX files from Markdown.")
    parser.add_argument("--all", action="store_true", help="Build every Markdown file in the package.")
    parser.add_argument("--source", type=Path, help="Single Markdown file to build.")
    parser.add_argument("--out-root", type=Path, default=DEFAULT_OUT_ROOT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--brand", default="veox")
    parser.add_argument("--clean", action="store_true", help="Remove output root before building.")
    args = parser.parse_args()

    if args.clean and args.out_root.exists():
        shutil.rmtree(args.out_root)

    manifest = load_manifest(args.manifest)
    if args.all:
        sources = discover_markdown(PACKAGE_ROOT)
    elif args.source:
        sources = [args.source.resolve()]
    else:
        parser.error("Use --all or --source")

    warn_unmanifested(sources, manifest)
    built: list[Path] = []
    for source in sources:
        if not source.exists() or source.suffix.lower() != ".md":
            raise SystemExit(f"Not a Markdown source: {source}")
        target = target_for(source, args.out_root)
        write_docx(source, target, manifest, brand=args.brand)
        built.append(target)
        print(f"built {target.relative_to(PACKAGE_ROOT)}")

    print(f"built {len(built)} docx files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
