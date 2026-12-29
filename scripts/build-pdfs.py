"""Reproducible PDF & Presentation Slide Deck Builder for Python in Practice 2027.

Generates professionally typeset PDFs directly from repository Markdown sources
using ReportLab Platypus and markdown-it-py (zero external C/GTK dependencies):

Core documents (A4 portrait, cover page, auto TOC, running headers/footers):
  1. deliverables/curriculum/python-in-practice-2027-detailed-curriculum.pdf
  2. deliverables/workbooks/python-in-practice-2027-participant-workbook.pdf
  3. deliverables/workbooks/python-in-practice-2027-facilitator-guide.pdf
  4. deliverables/sponsorship/python-in-practice-2027-sponsorship-prospectus.pdf
  5. deliverables/workbooks/python-in-practice-2027-full-event-agenda.pdf

Presentation slide decks (16:9 landscape dark-navy theme, parsed from Marp slides.md):
  6. deliverables/slides/session-01-slides.pdf
  7. deliverables/slides/session-02-slides.pdf
  8. deliverables/slides/session-03-slides.pdf
  9. deliverables/slides/session-04-slides.pdf

Also copies generated PDFs into website/public/downloads/ for direct web downloads.
"""

from __future__ import annotations

import html
import re
import shutil
from pathlib import Path
from typing import Any

from markdown_it import MarkdownIt
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, StyleSheet1
from reportlab.lib.units import cm, inch
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    HRFlowable,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parent.parent
DELIVERABLES = ROOT / "deliverables"
WEBSITE_DOWNLOADS = ROOT / "website" / "public" / "downloads"

# Event visual identity palette (dark navy, off-white, blue, teal)
NAVY = colors.HexColor("#0B1220")
NAVY_MID = colors.HexColor("#132038")
SLATE = colors.HexColor("#334155")
MUTED = colors.HexColor("#64748B")
OFF_WHITE = colors.HexColor("#F8FAFC")
BORDER = colors.HexColor("#CBD5E1")
BLUE = colors.HexColor("#1D4ED8")
BLUE_LIGHT = colors.HexColor("#38BDF8")
TEAL = colors.HexColor("#0D9488")
TEAL_LIGHT = colors.HexColor("#5EEAD4")
CODE_BG = colors.HexColor("#0F172A")
CODE_FG = colors.HexColor("#E2E8F0")
CALLOUT_BG = colors.HexColor("#EFF6FF")

UNICODE_REPLACEMENTS: dict[str, str] = {
    "\u2014": "--",   # em dash
    "\u2013": "-",    # en dash
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2026": "...",
    "\u2022": "*",
    "\u00b7": "|",
    "\u00d7": "x",
    "\u00b2": "^2",
    "\u2192": "->",
    "\u2190": "<-",
    "\u2194": "<->",
    "\u21d2": "=>",
    "\u2502": "|",
    "\u251c": "+",
    "\u2514": "+",
    "\u2500": "-",
    "\u25bc": "v",
    "\u25ba": ">",
    "\u2610": "[ ]",
    "\u2713": "[x]",
    "\u2705": "[OK]",
    "\u2264": "<=",
    "\u2265": ">=",
    "\u202f": " ",
    "\u00a0": " ",
}


def clean_text(text: str) -> str:
    """Replace unsupported glyphs with crisp Latin-1/ASCII equivalents for PDF fonts."""
    for src, dst in UNICODE_REPLACEMENTS.items():
        text = text.replace(src, dst)
    return text.encode("latin-1", errors="replace").decode("latin-1")


def escape_inline(text: str) -> str:
    """HTML-escape inline text while keeping clean glyphs."""
    return html.escape(clean_text(text), quote=False)


def strip_frontmatter(md_text: str) -> str:
    """Remove YAML frontmatter delimited by --- at the top of a file."""
    if md_text.startswith("---"):
        parts = md_text.split("---", 2)
        if len(parts) == 3:
            return parts[2].lstrip("\r\n")
    return md_text


def render_inline_children(tokens: list[Any] | None, code_color: str = "#0F766E") -> str:
    """Convert markdown-it inline tokens into ReportLab XML markup."""
    if not tokens:
        return ""
    out: list[str] = []
    bold_open = False
    em_open = False
    link_open = False

    for tok in tokens:
        t = tok.type
        if t == "text":
            out.append(escape_inline(tok.content))
        elif t == "code_inline":
            out.append(
                f'<font name="Courier" color="{code_color}">'
                f"{escape_inline(tok.content)}</font>"
            )
        elif t == "strong_open":
            bold_open = True
            out.append("<b>")
        elif t == "strong_close":
            if bold_open:
                out.append("</b>")
                bold_open = False
        elif t == "em_open":
            em_open = True
            out.append("<i>")
        elif t == "em_close":
            if em_open:
                out.append("</i>")
                em_open = False
        elif t == "link_open":
            href = tok.attrGet("href") or ""
            if href.startswith("http"):
                link_open = True
                out.append(f'<a href="{html.escape(href, quote=True)}" color="#1D4ED8">')
            else:
                link_open = False
        elif t == "link_close":
            if link_open:
                out.append("</a>")
                link_open = False
        elif t in ("softbreak", "hardbreak"):
            out.append("<br/>" if t == "hardbreak" else " ")
        elif tok.content:
            out.append(escape_inline(tok.content))

    if em_open:
        out.append("</i>")
    if bold_open:
        out.append("</b>")
    if link_open:
        out.append("</a>")
    return "".join(out)


def build_styles() -> StyleSheet1:
    """Create a cohesive stylesheet for portrait workshop PDFs."""
    styles = StyleSheet1()
    styles.add(ParagraphStyle(
        name="Normal",
        fontName="Helvetica",
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="H1",
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=22,
        textColor=NAVY,
        spaceBefore=12,
        spaceAfter=7,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="H2",
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=16.5,
        textColor=BLUE,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="H3",
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=14,
        textColor=TEAL,
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="BulletItem",
        parent=styles["Normal"],
        leftIndent=14,
        bulletIndent=4,
        spaceAfter=3,
    ))
    styles.add(ParagraphStyle(
        name="Callout",
        fontName="Helvetica",
        fontSize=9.0,
        leading=13,
        textColor=NAVY_MID,
        leftIndent=8,
        rightIndent=8,
        spaceBefore=4,
        spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="CodeBlock",
        fontName="Courier",
        fontSize=7.8,
        leading=10.8,
        textColor=CODE_FG,
        leftIndent=0,
        rightIndent=0,
    ))
    styles.add(ParagraphStyle(
        name="TableHeader",
        fontName="Helvetica-Bold",
        fontSize=8.3,
        leading=11,
        textColor=colors.white,
    ))
    styles.add(ParagraphStyle(
        name="TableCell",
        fontName="Helvetica",
        fontSize=8.2,
        leading=11.2,
        textColor=colors.HexColor("#1E293B"),
    ))
    styles.add(ParagraphStyle(
        name="TOCH1",
        fontName="Helvetica-Bold",
        fontSize=9.8,
        leading=14,
        textColor=NAVY,
        spaceBefore=4,
    ))
    styles.add(ParagraphStyle(
        name="TOCH2",
        fontName="Helvetica",
        fontSize=8.8,
        leading=12.5,
        textColor=SLATE,
        leftIndent=16,
    ))
    return styles


def make_code_box(code: str, width: float, styles: StyleSheet1) -> Table:
    """Render a dark-navy code block box that handles long lines cleanly."""
    cleaned = clean_text(code.rstrip("\n"))
    max_chars = max(58, int((width - 20) / 4.75))
    wrapped_lines: list[str] = []
    for line in cleaned.splitlines():
        if len(line) <= max_chars:
            wrapped_lines.append(line)
        else:
            while len(line) > max_chars:
                wrapped_lines.append(line[:max_chars])
                line = "  " + line[max_chars:]
            wrapped_lines.append(line)
    pre = Preformatted("\n".join(wrapped_lines) or " ", styles["CodeBlock"])
    tbl = Table([[pre]], colWidths=[width])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#334155")),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return tbl


def make_callout(markup: str, width: float, styles: StyleSheet1) -> Table:
    para = Paragraph(markup, styles["Callout"])
    tbl = Table([[para]], colWidths=[width])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CALLOUT_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, BLUE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return tbl


def parse_markdown_to_flowables(
    md_text: str,
    styles: StyleSheet1,
    usable_width: float,
    section_prefix: str = "",
) -> list[Flowable]:
    """Convert Markdown text into ReportLab Platypus flowables."""
    parser = MarkdownIt("commonmark").enable("table")
    tokens = parser.parse(strip_frontmatter(md_text))
    flowables: list[Flowable] = []

    i = 0
    in_blockquote = False
    bq_parts: list[str] = []
    list_stack: list[tuple[str, int]] = []  # (type, counter)

    while i < len(tokens):
        tok = tokens[i]
        t = tok.type

        if t == "heading_open":
            level = int(tok.tag[1])
            inline_tok = tokens[i + 1]
            markup = render_inline_children(inline_tok.children)
            plain = clean_text("".join(
                c.content for c in (inline_tok.children or []) if c.content
            ))
            style_name = "H1" if level == 1 else ("H2" if level == 2 else "H3")
            if section_prefix and level == 1 and section_prefix not in plain:
                markup = f'<font color="#0D9488">{escape_inline(section_prefix)}</font>  {markup}'
            p = Paragraph(markup, styles[style_name])
            p._toc_level = 0 if level == 1 else (1 if level == 2 else -1)  # type: ignore[attr-defined]
            p._toc_text = f"{section_prefix} {plain}".strip() if (section_prefix and level == 1) else plain  # type: ignore[attr-defined]
            flowables.append(p)
            if level == 1:
                flowables.append(HRFlowable(width="100%", thickness=1.0, color=TEAL, spaceAfter=6))
            i += 3
            continue

        if t == "blockquote_open":
            in_blockquote = True
            bq_parts = []
            i += 1
            continue

        if t == "blockquote_close":
            in_blockquote = False
            if bq_parts:
                flowables.append(make_callout(" ".join(bq_parts), usable_width, styles))
                flowables.append(Spacer(1, 5))
            i += 1
            continue

        if t == "bullet_list_open":
            list_stack.append(("ul", 0))
            i += 1
            continue
        if t == "bullet_list_close":
            list_stack.pop()
            flowables.append(Spacer(1, 3))
            i += 1
            continue
        if t == "ordered_list_open":
            list_stack.append(("ol", 0))
            i += 1
            continue
        if t == "ordered_list_close":
            list_stack.pop()
            flowables.append(Spacer(1, 3))
            i += 1
            continue

        if t == "list_item_open" and list_stack:
            kind, count = list_stack[-1]
            list_stack[-1] = (kind, count + 1)
            i += 1
            continue

        if t == "paragraph_open":
            inline_tok = tokens[i + 1]
            markup = render_inline_children(inline_tok.children)
            if in_blockquote:
                bq_parts.append(markup)
            elif list_stack:
                kind, count = list_stack[-1]
                bullet = "&bull;" if kind == "ul" else f"{count}."
                indent_extra = (len(list_stack) - 1) * 12
                pstyle = ParagraphStyle(
                    name=f"B_{len(list_stack)}_{count}",
                    parent=styles["BulletItem"],
                    leftIndent=14 + indent_extra,
                    bulletIndent=4 + indent_extra,
                )
                flowables.append(Paragraph(markup, pstyle, bulletText=bullet))
            elif markup.strip():
                flowables.append(Paragraph(markup, styles["Normal"]))
            i += 3
            continue

        if t in ("fence", "code_block"):
            flowables.append(Spacer(1, 3))
            flowables.append(make_code_box(tok.content, usable_width, styles))
            flowables.append(Spacer(1, 6))
            i += 1
            continue

        if t == "hr":
            flowables.append(HRFlowable(width="100%", thickness=0.6, color=BORDER, spaceBefore=5, spaceAfter=5))
            i += 1
            continue

        if t == "table_open":
            rows: list[list[Paragraph]] = []
            col_count = 0
            i += 1
            while i < len(tokens) and tokens[i].type != "table_close":
                if tokens[i].type == "tr_open":
                    row_cells: list[Paragraph] = []
                    is_header = False
                    i += 1
                    while i < len(tokens) and tokens[i].type != "tr_close":
                        if tokens[i].type in ("th_open", "td_open"):
                            is_header = tokens[i].type == "th_open"
                            inline_cell = tokens[i + 1]
                            cell_markup = render_inline_children(
                                inline_cell.children,
                                code_color="#E2E8F0" if is_header else "#0F766E",
                            )
                            cell_style = styles["TableHeader"] if is_header else styles["TableCell"]
                            row_cells.append(Paragraph(cell_markup or " ", cell_style))
                            i += 3
                        else:
                            i += 1
                    if row_cells:
                        col_count = max(col_count, len(row_cells))
                        rows.append(row_cells)
                i += 1
            if rows and col_count:
                # Pad uneven rows if any
                for r in rows:
                    while len(r) < col_count:
                        r.append(Paragraph(" ", styles["TableCell"]))
                # Smart column sizing: give short numeric/time columns less width
                weights = []
                for c in range(col_count):
                    max_len = max(len(r[c].getPlainText()) for r in rows)
                    weights.append(max(10.0, min(52.0, float(max_len))))
                total_w = sum(weights)
                col_widths = [usable_width * (w / total_w) for w in weights]
                tbl = Table(rows, colWidths=col_widths, repeatRows=1)
                tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, OFF_WHITE]),
                    ("GRID", (0, 0), (-1, -1), 0.45, BORDER),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]))
                flowables.append(Spacer(1, 3))
                flowables.append(tbl)
                flowables.append(Spacer(1, 7))
            i += 1
            continue

        i += 1

    return flowables


class BrandedDocTemplate(BaseDocTemplate):
    """Multi-page document template with dark-navy cover, auto-TOC, and running chrome."""

    def __init__(self, filename: str, doc_title: str, doc_subtitle: str, **kw: Any) -> None:
        self.doc_title = clean_text(doc_title)
        self.doc_subtitle = clean_text(doc_subtitle)
        super().__init__(filename, pagesize=A4, **kw)

        page_w, page_h = A4
        margin_x = 1.8 * cm
        margin_top = 2.0 * cm
        margin_bot = 1.8 * cm
        self.usable_width = page_w - 2 * margin_x

        cover_frame = Frame(0, 0, page_w, page_h, id="cover", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        body_frame = Frame(
            margin_x, margin_bot, self.usable_width, page_h - margin_top - margin_bot, id="body"
        )
        self.addPageTemplates([
            PageTemplate(id="Cover", frames=[cover_frame], onPage=self._draw_cover),
            PageTemplate(id="Body", frames=[body_frame], onPage=self._draw_chrome),
        ])

    def _draw_cover(self, canvas: Any, doc: Any) -> None:
        w, h = A4
        canvas.saveState()
        # Full dark-navy background
        canvas.setFillColor(NAVY)
        canvas.rect(0, 0, w, h, stroke=0, fill=1)

        # Accent teal & blue geometric side bars
        canvas.setFillColor(TEAL)
        canvas.rect(0, 0, 0.55 * cm, h, stroke=0, fill=1)
        canvas.setFillColor(BLUE_LIGHT)
        canvas.rect(0.55 * cm, 0, 0.15 * cm, h, stroke=0, fill=1)

        # Subtle code-inspired background grid lines
        canvas.setStrokeColor(colors.HexColor("#16233B"))
        canvas.setLineWidth(0.5)
        for y in range(60, int(h), 42):
            canvas.line(1.8 * cm, y, w - 1.8 * cm, y)

        # Top eyebrow badge
        canvas.setFillColor(TEAL_LIGHT)
        canvas.setFont("Helvetica-Bold", 10)
        canvas.drawString(2.3 * cm, h - 3.6 * cm, "GDG ON CAMPUS ZETECH  |  OPEN PYTHON EDUCATION")

        # Main event title
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 32)
        canvas.drawString(2.3 * cm, h - 6.0 * cm, "Python in Practice")
        canvas.setFillColor(BLUE_LIGHT)
        canvas.drawString(2.3 * cm, h - 7.3 * cm, "2027")

        # Divider bar
        canvas.setFillColor(TEAL)
        canvas.rect(2.3 * cm, h - 8.2 * cm, 5.0 * cm, 0.16 * cm, stroke=0, fill=1)

        # Document title
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 20)
        canvas.drawString(2.3 * cm, h - 10.0 * cm, self.doc_title)

        # Subtitle
        canvas.setFillColor(colors.HexColor("#CBD5E1"))
        canvas.setFont("Helvetica", 12)
        canvas.drawString(2.3 * cm, h - 11.0 * cm, self.doc_subtitle)

        # Key metadata panel
        panel_y = 4.2 * cm
        panel_h = 6.2 * cm
        canvas.setFillColor(NAVY_MID)
        canvas.roundRect(2.3 * cm, panel_y, w - 4.6 * cm, panel_h, 8, stroke=0, fill=1)
        canvas.setStrokeColor(colors.HexColor("#1E3A5F"))
        canvas.roundRect(2.3 * cm, panel_y, w - 4.6 * cm, panel_h, 8, stroke=1, fill=0)

        meta_rows = [
            ("Event Date", "Friday, June 18, 2027  |  8:00 AM - 5:00 PM EAT (UTC+3)"),
            ("Proposed Venue", "Zetech University, Ruiru, Kiambu County, Kenya (pending confirmation)"),
            ("Format", "One-day in-person workshop  |  6 hours hands-on Python instruction"),
            ("Scale", "Expected 100+ participants  |  6 planned mentors (10:1 target ratio)"),
            ("Organiser", "GDG on Campus Zetech (independent student developer community)"),
            ("License", "MIT License  |  Public reusable educational materials"),
        ]
        y_cursor = panel_y + panel_h - 1.0 * cm
        for label, val in meta_rows:
            canvas.setFillColor(TEAL_LIGHT)
            canvas.setFont("Helvetica-Bold", 8.5)
            canvas.drawString(2.9 * cm, y_cursor, label.upper())
            canvas.setFillColor(colors.HexColor("#F1F5F9"))
            canvas.setFont("Helvetica", 9.5)
            canvas.drawString(6.4 * cm, y_cursor, val)
            y_cursor -= 0.85 * cm

        # Footer disclaimer
        canvas.setFillColor(colors.HexColor("#94A3B8"))
        canvas.setFont("Helvetica", 7.8)
        canvas.drawString(
            2.3 * cm,
            1.8 * cm,
            "Note: Google is not funding, sponsoring, or officially endorsing this event. Prospective contributors, venue & USD 300 sponsorship remain unconfirmed.",
        )
        canvas.restoreState()

    def _draw_chrome(self, canvas: Any, doc: Any) -> None:
        w, h = A4
        canvas.saveState()
        # Running header
        canvas.setStrokeColor(TEAL)
        canvas.setLineWidth(0.9)
        canvas.line(1.8 * cm, h - 1.35 * cm, w - 1.8 * cm, h - 1.35 * cm)
        canvas.setFillColor(NAVY)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.drawString(1.8 * cm, h - 1.15 * cm, "PYTHON IN PRACTICE 2027")
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 8)
        canvas.drawRightString(w - 1.8 * cm, h - 1.15 * cm, self.doc_title)

        # Running footer
        canvas.setStrokeColor(BORDER)
        canvas.setLineWidth(0.5)
        canvas.line(1.8 * cm, 1.35 * cm, w - 1.8 * cm, 1.35 * cm)
        canvas.setFillColor(MUTED)
        canvas.setFont("Helvetica", 7.8)
        canvas.drawString(1.8 * cm, 0.9 * cm, "Organised by GDG on Campus Zetech  |  Friday, June 18, 2027")
        canvas.drawRightString(w - 1.8 * cm, 0.9 * cm, f"Page {doc.page}")
        canvas.restoreState()

    def afterFlowable(self, flowable: Flowable) -> None:
        lvl = getattr(flowable, "_toc_level", -1)
        if lvl in (0, 1):
            text = getattr(flowable, "_toc_text", "")
            key = f"toc_{hash(text)}_{self.page}"
            self.canv.bookmarkPage(key)
            self.notify("TOCEntry", (lvl, clean_text(text), self.page, key))


def build_portrait_pdf(
    output_path: Path,
    doc_title: str,
    doc_subtitle: str,
    sections: list[tuple[str, Path]],
    include_toc: bool = True,
) -> None:
    """Assemble multiple Markdown files into one branded portrait PDF."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    styles = build_styles()
    doc = BrandedDocTemplate(
        str(output_path),
        doc_title=doc_title,
        doc_subtitle=doc_subtitle,
        title=doc_title,
        author="GDG on Campus Zetech",
    )

    story: list[Flowable] = [NextPageTemplate("Body"), PageBreak()]

    if include_toc:
        toc = TableOfContents()
        toc.levelStyles = [styles["TOCH1"], styles["TOCH2"]]
        story.append(Paragraph("Table of Contents", styles["H1"]))
        story.append(HRFlowable(width="100%", thickness=1.0, color=TEAL, spaceAfter=10))
        story.append(toc)
        story.append(PageBreak())

    for idx, (prefix, md_path) in enumerate(sections):
        if idx > 0:
            story.append(PageBreak())
        content = md_path.read_text(encoding="utf-8")
        story.extend(parse_markdown_to_flowables(content, styles, doc.usable_width, section_prefix=prefix))

    if include_toc:
        doc.multiBuild(story)
    else:
        doc.build(story)


def build_slide_deck_pdf(slides_md_path: Path, output_path: Path, session_label: str) -> None:
    """Render a Marp Markdown slide deck into a 16:9 landscape dark-navy PDF."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    raw = strip_frontmatter(slides_md_path.read_text(encoding="utf-8"))
    slides = [s.strip() for s in re.split(r"(?m)^---\s*$", raw) if s.strip()]

    slide_size = (13.333 * inch, 7.5 * inch)  # 16:9 widescreen
    w, h = slide_size
    mx = 0.85 * inch
    usable_w = w - 2 * mx

    def draw_slide_bg(canvas: Any, doc: Any) -> None:
        canvas.saveState()
        canvas.setFillColor(NAVY)
        canvas.rect(0, 0, w, h, stroke=0, fill=1)
        canvas.setFillColor(TEAL)
        canvas.rect(0, 0, 0.16 * inch, h, stroke=0, fill=1)
        canvas.setFillColor(BLUE_LIGHT)
        canvas.rect(0.16 * inch, 0, 0.05 * inch, h, stroke=0, fill=1)
        # Footer
        canvas.setStrokeColor(colors.HexColor("#1E293B"))
        canvas.setLineWidth(0.7)
        canvas.line(mx, 0.62 * inch, w - mx, 0.62 * inch)
        canvas.setFillColor(colors.HexColor("#94A3B8"))
        canvas.setFont("Helvetica", 9.5)
        canvas.drawString(mx, 0.34 * inch, f"Python in Practice 2027  |  GDG on Campus Zetech  |  {clean_text(session_label)}")
        canvas.drawRightString(w - mx, 0.34 * inch, f"{doc.page} / {len(slides)}")
        canvas.restoreState()

    s_title = ParagraphStyle("STitle", fontName="Helvetica-Bold", fontSize=34, leading=40, textColor=BLUE_LIGHT, spaceAfter=14)
    s_h2 = ParagraphStyle("SH2", fontName="Helvetica-Bold", fontSize=24, leading=30, textColor=BLUE_LIGHT, spaceAfter=12)
    s_h3 = ParagraphStyle("SH3", fontName="Helvetica-Bold", fontSize=16, leading=21, textColor=TEAL_LIGHT, spaceBefore=8, spaceAfter=6)
    s_body = ParagraphStyle("SBody", fontName="Helvetica", fontSize=14.5, leading=21, textColor=colors.HexColor("#F1F5F9"), spaceAfter=8)
    s_bullet = ParagraphStyle("SBullet", parent=s_body, leftIndent=22, bulletIndent=8, spaceAfter=7)
    s_code = ParagraphStyle("SCode", fontName="Courier", fontSize=11, leading=15, textColor=TEAL_LIGHT)
    s_th = ParagraphStyle("STH", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=colors.white)
    s_td = ParagraphStyle("STD", fontName="Helvetica", fontSize=12, leading=16, textColor=colors.HexColor("#E2E8F0"))

    parser = MarkdownIt("commonmark").enable("table")
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=slide_size,
        leftMargin=mx,
        rightMargin=mx,
        topMargin=0.72 * inch,
        bottomMargin=0.82 * inch,
        title=f"Python in Practice 2027 — {session_label}",
        author="GDG on Campus Zetech",
    )

    story: list[Flowable] = []
    for s_idx, slide_md in enumerate(slides):
        if s_idx > 0:
            story.append(PageBreak())
        if s_idx == 0:
            story.append(Spacer(1, 1.3 * inch))
        tokens = parser.parse(slide_md)
        i = 0
        list_kind: str | None = None
        list_num = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok.type == "heading_open":
                lvl = int(tok.tag[1])
                markup = render_inline_children(tokens[i + 1].children, code_color="#5EEAD4")
                if lvl == 1:
                    story.append(Paragraph(markup, s_title))
                elif lvl == 2:
                    story.append(Paragraph(markup, s_h2))
                    if s_idx > 0:
                        story.append(HRFlowable(width="100%", thickness=1.2, color=TEAL, spaceAfter=12))
                else:
                    story.append(Paragraph(markup, s_h3))
                i += 3
            elif tok.type == "bullet_list_open":
                list_kind = "ul"
                i += 1
            elif tok.type == "ordered_list_open":
                list_kind = "ol"
                list_num = 0
                i += 1
            elif tok.type in ("bullet_list_close", "ordered_list_close"):
                list_kind = None
                story.append(Spacer(1, 4))
                i += 1
            elif tok.type == "list_item_open":
                list_num += 1
                i += 1
            elif tok.type == "paragraph_open":
                markup = render_inline_children(tokens[i + 1].children, code_color="#5EEAD4")
                if list_kind == "ul":
                    story.append(Paragraph(markup, s_bullet, bulletText="&bull;"))
                elif list_kind == "ol":
                    story.append(Paragraph(markup, s_bullet, bulletText=f"{list_num}."))
                else:
                    story.append(Paragraph(markup, s_body))
                i += 3
            elif tok.type in ("fence", "code_block"):
                pre = Preformatted(clean_text(tok.content.rstrip("\n")), s_code)
                box = Table([[pre]], colWidths=[usable_w])
                box.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
                    ("BOX", (0, 0), (-1, -1), 0.9, colors.HexColor("#334155")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 14),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 14),
                    ("TOPPADDING", (0, 0), (-1, -1), 10),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                ]))
                story.append(Spacer(1, 4))
                story.append(box)
                story.append(Spacer(1, 10))
                i += 1
            elif tok.type == "table_open":
                rows: list[list[Paragraph]] = []
                ncols = 0
                i += 1
                while i < len(tokens) and tokens[i].type != "table_close":
                    if tokens[i].type == "tr_open":
                        row: list[Paragraph] = []
                        i += 1
                        while i < len(tokens) and tokens[i].type != "tr_close":
                            if tokens[i].type in ("th_open", "td_open"):
                                is_h = tokens[i].type == "th_open"
                                m = render_inline_children(tokens[i + 1].children, code_color="#5EEAD4")
                                row.append(Paragraph(m or " ", s_th if is_h else s_td))
                                i += 3
                            else:
                                i += 1
                        if row:
                            ncols = max(ncols, len(row))
                            rows.append(row)
                    i += 1
                if rows and ncols:
                    tbl = Table(rows, colWidths=[usable_w / ncols] * ncols)
                    tbl.setStyle(TableStyle([
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A5F")),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#0F172A"), colors.HexColor("#132038")]),
                        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#334155")),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 10),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                        ("TOPPADDING", (0, 0), (-1, -1), 8),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                    ]))
                    story.append(Spacer(1, 6))
                    story.append(tbl)
                    story.append(Spacer(1, 10))
                i += 1
            else:
                i += 1

    doc.build(story, onFirstPage=draw_slide_bg, onLaterPages=draw_slide_bg)


def main() -> None:
    print("Building Python in Practice 2027 PDF deliverables...")

    # 1. Detailed Curriculum
    curriculum_pdf = DELIVERABLES / "curriculum" / "python-in-practice-2027-detailed-curriculum.pdf"
    build_portrait_pdf(
        curriculum_pdf,
        doc_title="Detailed Technical Curriculum",
        doc_subtitle="6 Hours of Hands-On Python, FastAPI, AI & Collaborative Engineering",
        sections=[
            ("Overview:", ROOT / "docs" / "curriculum" / "index.md"),
            ("Session 1:", ROOT / "docs" / "curriculum" / "session-01-python-under-the-hood.md"),
            ("Session 1 Lab:", ROOT / "curriculum" / "session-01" / "participant-workbook.md"),
            ("Session 2:", ROOT / "docs" / "curriculum" / "session-02-python-apis.md"),
            ("Session 2 Lab:", ROOT / "curriculum" / "session-02" / "participant-workbook.md"),
            ("Session 3:", ROOT / "docs" / "curriculum" / "session-03-python-ai.md"),
            ("Session 3 Lab:", ROOT / "curriculum" / "session-03" / "participant-workbook.md"),
            ("Session 4:", ROOT / "docs" / "curriculum" / "session-04-build-challenge.md"),
            ("Challenge Brief:", ROOT / "curriculum" / "session-04" / "challenge-brief.md"),
            ("Rubric:", ROOT / "curriculum" / "session-04" / "evaluation-rubric.md"),
        ],
    )
    print(f"  [OK] {curriculum_pdf.relative_to(ROOT)}")

    # 2. Combined Participant Workbook
    workbook_pdf = DELIVERABLES / "workbooks" / "python-in-practice-2027-participant-workbook.pdf"
    build_portrait_pdf(
        workbook_pdf,
        doc_title="Participant Workbook",
        doc_subtitle="Setup Guide, Practical Exercises, Expected Outputs & Build Challenge Canvas",
        sections=[
            ("Setup:", ROOT / "docs" / "participant-guide.md"),
            ("Session 1:", ROOT / "curriculum" / "session-01" / "participant-workbook.md"),
            ("Session 2:", ROOT / "curriculum" / "session-02" / "participant-workbook.md"),
            ("Session 3:", ROOT / "curriculum" / "session-03" / "participant-workbook.md"),
            ("Session 4:", ROOT / "curriculum" / "session-04" / "participant-workbook.md"),
            ("Build Guide:", ROOT / "curriculum" / "session-04" / "participant-guide.md"),
            ("Help:", ROOT / "resources" / "troubleshooting" / "common-issues.md"),
        ],
    )
    print(f"  [OK] {workbook_pdf.relative_to(ROOT)}")

    # 3. Facilitator & Mentor Guide
    facilitator_pdf = DELIVERABLES / "workbooks" / "python-in-practice-2027-facilitator-guide.pdf"
    build_portrait_pdf(
        facilitator_pdf,
        doc_title="Facilitator & Mentor Guide",
        doc_subtitle="Minute-by-Minute Teaching Plans, Mentoring Playbook & Conduct Procedures",
        sections=[
            ("Handbook:", ROOT / "docs" / "mentors" / "mentor-handbook.md"),
            ("Session 1:", ROOT / "curriculum" / "session-01" / "instructor-guide.md"),
            ("Session 2:", ROOT / "curriculum" / "session-02" / "instructor-guide.md"),
            ("Session 3:", ROOT / "curriculum" / "session-03" / "instructor-guide.md"),
            ("Session 4:", ROOT / "curriculum" / "session-04" / "instructor-guide.md"),
            ("Rubric:", ROOT / "curriculum" / "session-04" / "evaluation-rubric.md"),
            ("Safety:", ROOT / "docs" / "reporting-procedure.md"),
        ],
    )
    print(f"  [OK] {facilitator_pdf.relative_to(ROOT)}")

    # 4. Sponsorship Prospectus
    sponsorship_pdf = DELIVERABLES / "sponsorship" / "python-in-practice-2027-sponsorship-prospectus.pdf"
    build_portrait_pdf(
        sponsorship_pdf,
        doc_title="Sponsorship Prospectus",
        doc_subtitle="Partner Opportunities, Proposed Tiers, Budget & Governance Commitments",
        sections=[
            ("Prospectus:", ROOT / "docs" / "sponsorship" / "prospectus.md"),
            ("Tiers:", ROOT / "docs" / "sponsorship" / "sponsorship-tiers.md"),
            ("Budget:", ROOT / "docs" / "sponsorship" / "budget.md"),
            ("Agenda:", ROOT / "docs" / "agenda.md"),
            ("FAQ:", ROOT / "docs" / "sponsorship" / "partnership-faq.md"),
        ],
    )
    print(f"  [OK] {sponsorship_pdf.relative_to(ROOT)}")

    # 5. Full Event Agenda
    agenda_pdf = DELIVERABLES / "workbooks" / "python-in-practice-2027-full-event-agenda.pdf"
    build_portrait_pdf(
        agenda_pdf,
        doc_title="Full Event Agenda",
        doc_subtitle="Friday, June 18, 2027  |  8:00 AM - 5:00 PM EAT (UTC+3)",
        sections=[
            ("Programme:", ROOT / "docs" / "agenda.md"),
            ("About:", ROOT / "docs" / "about.md"),
            ("Contributors:", ROOT / "docs" / "speakers-and-mentors.md"),
            ("Code of Conduct:", ROOT / "docs" / "code-of-conduct.md"),
        ],
        include_toc=False,
    )
    print(f"  [OK] {agenda_pdf.relative_to(ROOT)}")

    # 6–9. Slide Deck PDFs (16:9 landscape)
    slide_specs = [
        ("session-01", "Session 1: Python Under the Hood (9:15 - 10:45 AM EAT)"),
        ("session-02", "Session 2: From Code to Production - APIs (11:00 AM - 12:30 PM EAT)"),
        ("session-03", "Session 3: Python Meets AI (1:15 - 2:45 PM EAT)"),
        ("session-04", "Session 4: The Python Build Challenge (3:00 - 4:30 PM EAT)"),
    ]
    slide_outputs: list[Path] = []
    for slug, label in slide_specs:
        out_slide = DELIVERABLES / "slides" / f"{slug}-slides.pdf"
        build_slide_deck_pdf(ROOT / "curriculum" / slug / "slides.md", out_slide, label)
        slide_outputs.append(out_slide)
        print(f"  [OK] {out_slide.relative_to(ROOT)}")

    # Mirror all generated PDFs into website/public/downloads/
    WEBSITE_DOWNLOADS.mkdir(parents=True, exist_ok=True)
    all_pdfs = [
        curriculum_pdf,
        workbook_pdf,
        facilitator_pdf,
        sponsorship_pdf,
        agenda_pdf,
        *slide_outputs,
    ]
    for pdf_path in all_pdfs:
        shutil.copy2(pdf_path, WEBSITE_DOWNLOADS / pdf_path.name)
    print(f"\nDone! Generated {len(all_pdfs)} PDFs and mirrored to website/public/downloads/.")


if __name__ == "__main__":
    main()
