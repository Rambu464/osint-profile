"""
Executive Markdown-to-PDF exporter for OSINT Spokesperson & Infrastructure Dossiers.

Uses ReportLab (bundled with OpenOSINT in .venv) with Windows TrueType Unicode font
support, styled tables, clickable links, colored Confidence Grade badges [A]-[D],
callout blockquotes, and page numbering.

Usage:
    .\.venv\Scripts\python.exe .agents\skills\spokesperson-profiler\scripts\export_dossier_pdf.py dossiers\target.md
"""

from __future__ import annotations

import html
import os
import re
import sys
from pathlib import Path
from typing import Any

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

# Color Palette — Executive Navy & Slate
NAVY = colors.HexColor("#0F2942")
SLATE_DARK = colors.HexColor("#1E293B")
SLATE_TEXT = colors.HexColor("#334155")
SLATE_MUTED = colors.HexColor("#64748B")
BORDER_LIGHT = colors.HexColor("#CBD5E1")
BG_SOFT = colors.HexColor("#F8FAFC")
BG_CALLOUT = colors.HexColor("#F1F5F9")
ACCENT_BLUE = colors.HexColor("#1D4ED8")

GRADE_COLORS = {
    "A": "#15803D",  # Green
    "B": "#1D4ED8",  # Blue
    "C": "#B45309",  # Amber
    "D": "#B91C1C",  # Red
}


def _register_fonts() -> tuple[str, str, str, str]:
    """Register Unicode-capable TrueType fonts from Windows Fonts if available."""
    win_fonts = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    candidates = [
        ("ArialUni", "arial.ttf", "arialbd.ttf", "ariali.ttf", "arialbi.ttf"),
        ("SegoeUI", "segoeui.ttf", "segoeuib.ttf", "segoeuii.ttf", "segoeuiz.ttf"),
        ("Calibri", "calibri.ttf", "calibrib.ttf", "calibrii.ttf", "calibriz.ttf"),
    ]
    for family, reg, bold, ital, boldital in candidates:
        p_reg = win_fonts / reg
        p_bold = win_fonts / bold
        p_ital = win_fonts / ital
        p_bi = win_fonts / boldital
        if p_reg.exists() and p_bold.exists():
            try:
                pdfmetrics.registerFont(TTFont(family, str(p_reg)))
                pdfmetrics.registerFont(TTFont(f"{family}-Bold", str(p_bold)))
                pdfmetrics.registerFont(
                    TTFont(f"{family}-Italic", str(p_ital if p_ital.exists() else p_reg))
                )
                pdfmetrics.registerFont(
                    TTFont(f"{family}-BoldItalic", str(p_bi if p_bi.exists() else p_bold))
                )
                pdfmetrics.registerFontFamily(
                    family,
                    normal=family,
                    bold=f"{family}-Bold",
                    italic=f"{family}-Italic",
                    boldItalic=f"{family}-BoldItalic",
                )
                return family, f"{family}-Bold", f"{family}-Italic", f"{family}-BoldItalic"
            except Exception:
                continue
    return "Helvetica", "Helvetica-Bold", "Helvetica-Oblique", "Helvetica-BoldOblique"


def _format_inline(text: str, mono_font: str = "Courier") -> str:
    """Convert inline Markdown (links, bold, italic, code, grade badges) to ReportLab XML."""
    # Unescape markdown literal \$ for clean display
    text = text.replace(r"\$", "$")
    # Escape XML entities first
    escaped = html.escape(text, quote=False)

    # Extract code spans first so inner markdown isn't touched
    code_placeholders: list[str] = []

    def _stash_code(m: re.Match[str]) -> str:
        inner = m.group(1)
        # Colorize confidence grades like `[A]` or `A` if bracketed
        grade_m = re.fullmatch(r"\[([ABCD])\]", inner)
        if grade_m:
            g = grade_m.group(1)
            col = GRADE_COLORS[g]
            snippet = f'<font name="{mono_font}" color="{col}"><b>[{g}]</b></font>'
        else:
            snippet = f'<font name="{mono_font}" color="#0F172A" backColor="#EEF2F7"> {inner} </font>'
        code_placeholders.append(snippet)
        return f"\x00CODE{len(code_placeholders) - 1}\x00"

    escaped = re.sub(r"`([^`]+)`", _stash_code, escaped)

    # Markdown links [label](url)
    def _link_repl(m: re.Match[str]) -> str:
        label, url = m.group(1), m.group(2)
        safe_url = url.replace('"', "&quot;")
        return f'<a href="{safe_url}" color="#1D4ED8"><u>{label}</u></a>'

    escaped = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", _link_repl, escaped)

    # Bold + Italic ***text***
    escaped = re.sub(r"\*\*\*((?:(?!\*\*\*).)+)\*\*\*", r"<b><i>\1</i></b>", escaped)
    # Bold **text** (supports nested *italic* inside bold)
    escaped = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<b>\1</b>", escaped)
    # Italic *text* (avoid matching standalone asterisks)
    escaped = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", escaped)

    # Bare grade badges [A]-[D] outside backticks
    for g, col in GRADE_COLORS.items():
        escaped = re.sub(
            rf"(?<!\w)\[{g}\](?!\w)",
            f'<font color="{col}"><b>[{g}]</b></font>',
            escaped,
        )

    # Restore code spans
    for idx, snippet in enumerate(code_placeholders):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", snippet)

    return escaped


def _build_styles(fonts: tuple[str, str, str, str]) -> dict[str, ParagraphStyle]:
    reg, bold, ital, _ = fonts
    base = getSampleStyleSheet()
    return {
        "kicker": ParagraphStyle(
            "Kicker",
            parent=base["Normal"],
            fontName=bold,
            fontSize=8,
            leading=10,
            textColor=ACCENT_BLUE,
            spaceAfter=2,
        ),
        "title": ParagraphStyle(
            "DocTitle",
            parent=base["Title"],
            fontName=bold,
            fontSize=16.5,
            leading=21,
            textColor=NAVY,
            alignment=TA_LEFT,
            spaceAfter=6,
        ),
        "meta": ParagraphStyle(
            "Meta",
            parent=base["Normal"],
            fontName=reg,
            fontSize=8.5,
            leading=12.5,
            textColor=SLATE_TEXT,
            spaceAfter=2,
        ),
        "h2": ParagraphStyle(
            "SecH2",
            parent=base["Heading2"],
            fontName=bold,
            fontSize=12,
            leading=16,
            textColor=NAVY,
            spaceBefore=12,
            spaceAfter=5,
            keepWithNext=True,
        ),
        "h3": ParagraphStyle(
            "SecH3",
            parent=base["Heading3"],
            fontName=bold,
            fontSize=10,
            leading=14,
            textColor=SLATE_DARK,
            spaceBefore=8,
            spaceAfter=3,
            keepWithNext=True,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontName=reg,
            fontSize=9,
            leading=13.5,
            textColor=SLATE_TEXT,
            alignment=TA_JUSTIFY,
            spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "Bullet",
            parent=base["Normal"],
            fontName=reg,
            fontSize=8.8,
            leading=13,
            textColor=SLATE_TEXT,
            leftIndent=12,
            firstLineIndent=-8,
            spaceAfter=3,
        ),
        "subbullet": ParagraphStyle(
            "SubBullet",
            parent=base["Normal"],
            fontName=reg,
            fontSize=8.6,
            leading=12.5,
            textColor=SLATE_TEXT,
            leftIndent=24,
            firstLineIndent=-8,
            spaceAfter=2.5,
        ),
        "quote": ParagraphStyle(
            "Quote",
            parent=base["Normal"],
            fontName=ital,
            fontSize=8.5,
            leading=12.5,
            textColor=SLATE_DARK,
            spaceAfter=0,
        ),
        "th": ParagraphStyle(
            "TableHeader",
            parent=base["Normal"],
            fontName=bold,
            fontSize=8,
            leading=10.5,
            textColor=colors.white,
        ),
        "td": ParagraphStyle(
            "TableCell",
            parent=base["Normal"],
            fontName=reg,
            fontSize=8,
            leading=11,
            textColor=SLATE_TEXT,
        ),
        "td_center": ParagraphStyle(
            "TableCellCenter",
            parent=base["Normal"],
            fontName=reg,
            fontSize=8,
            leading=11,
            textColor=SLATE_TEXT,
            alignment=TA_CENTER,
        ),
    }


def _parse_md_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-+[:]?", c.replace(" ", "")) for c in cells)


def _compute_col_widths(headers: list[str], rows: list[list[str]], avail_w: float) -> list[float]:
    ncols = len(headers)
    if ncols == 0:
        return []
    fixed: dict[int, float] = {}
    weights: dict[int, float] = {}
    for c in range(ncols):
        h_low = headers[c].lower().strip()
        if h_low in {"no", "#"}:
            fixed[c] = 10.5 * mm
        elif "grade" in h_low:
            fixed[c] = 15.0 * mm
        elif h_low in {"status", "jenjang", "tahun lulus"}:
            weights[c] = 1.15
        elif h_low == "periode":
            weights[c] = 1.25
        else:
            lens = [len(headers[c])] + [len(r[c]) for r in rows if c < len(r)]
            avg_len = sum(lens) / max(len(lens), 1)
            weights[c] = max(1.3, min(avg_len / 18.0 + 0.9, 3.6))

    rem_w = max(avail_w - sum(fixed.values()), avail_w * 0.4)
    total_w = sum(weights.values()) or 1.0
    widths: list[float] = []
    for c in range(ncols):
        if c in fixed:
            widths.append(fixed[c])
        else:
            widths.append(rem_w * (weights[c] / total_w))
    return widths


def _build_table_flowable(
    table_lines: list[str], styles: dict[str, ParagraphStyle], avail_w: float
) -> Table | None:
    parsed = [_parse_md_table_row(ln) for ln in table_lines if ln.strip()]
    if len(parsed) < 2:
        return None
    headers = parsed[0]
    start_idx = 2 if len(parsed) >= 2 and _is_separator_row(parsed[1]) else 1
    body_rows = parsed[start_idx:]
    ncols = len(headers)

    # Detect centered columns from separator row
    centered_cols: set[int] = set()
    if start_idx == 2:
        for idx, sep in enumerate(parsed[1]):
            s = sep.strip()
            if s.startswith(":") and s.endswith(":"):
                centered_cols.add(idx)

    data: list[list[Any]] = [
        [Paragraph(_format_inline(h), styles["th"]) for h in headers]
    ]
    for r in body_rows:
        padded = r + [""] * max(0, ncols - len(r))
        row_cells = []
        for idx, cell in enumerate(padded[:ncols]):
            # Auto-format single-letter grade in Grade column
            h_low = headers[idx].lower()
            cell_txt = cell
            if "grade" in h_low and re.fullmatch(r"`?[ABCD]`?", cell.strip()):
                g = cell.strip().strip("`")
                cell_txt = f"`[{g}]`"
            st = styles["td_center"] if idx in centered_cols or "grade" in h_low else styles["td"]
            row_cells.append(Paragraph(_format_inline(cell_txt), st))
        data.append(row_cells)

    col_widths = _compute_col_widths(headers, body_rows, avail_w)
    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BG_SOFT]),
                ("LINEBELOW", (0, 0), (-1, 0), 1.0, NAVY),
                ("GRID", (0, 1), (-1, -1), 0.35, BORDER_LIGHT),
                ("BOX", (0, 0), (-1, -1), 0.6, BORDER_LIGHT),
            ]
        )
    )
    return tbl


def _build_callout(quote_lines: list[str], styles: dict[str, ParagraphStyle], avail_w: float) -> Table:
    text = " ".join(ln.strip().lstrip(">").strip() for ln in quote_lines)
    p = Paragraph(_format_inline(text), styles["quote"])
    tbl = Table([[p]], colWidths=[avail_w])
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), BG_CALLOUT),
                ("LINEBEFORE", (0, 0), (0, -1), 3.0, ACCENT_BLUE),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return tbl


class NumberedCanvas(canvas.Canvas):
    """Canvas that renders clean header bar and 'Page X / Y' footer."""

    def __init__(self, *args: Any, doc_title: str = "", font_name: str = "Helvetica", **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._saved_page_states: list[dict[str, Any]] = []
        self._doc_title = doc_title
        self._font_name = font_name

    def showPage(self) -> None:
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self) -> None:
        total_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_chrome(total_pages)
            super().showPage()
        super().save()

    def _draw_chrome(self, total_pages: int) -> None:
        page_w, page_h = A4
        margin = 16 * mm
        self.saveState()
        # Subtle top header on pages 2+
        if self._pageNumber > 1:
            self.setStrokeColor(BORDER_LIGHT)
            self.setLineWidth(0.5)
            self.line(margin, page_h - 13 * mm, page_w - margin, page_h - 13 * mm)
            self.setFont(self._font_name, 7.5)
            self.setFillColor(SLATE_MUTED)
            self.drawString(margin, page_h - 11 * mm, self._doc_title[:85])
            self.drawRightString(page_w - margin, page_h - 11 * mm, "PASSIVE-FIRST PUBLIC OSINT")
        # Footer
        self.setStrokeColor(BORDER_LIGHT)
        self.setLineWidth(0.5)
        self.line(margin, 14 * mm, page_w - margin, 14 * mm)
        self.setFont(self._font_name, 7.5)
        self.setFillColor(SLATE_MUTED)
        self.drawString(
            margin,
            9.5 * mm,
            "OpenOSINT + Spokesperson Profiler — Public Sources Only (Anti-Doxxing)",
        )
        self.drawRightString(
            page_w - margin,
            9.5 * mm,
            f"Halaman {self._pageNumber} / {total_pages}",
        )
        self.restoreState()


def convert_md_to_pdf(md_path: Path, pdf_path: Path | None = None) -> Path:
    md_path = md_path.resolve()
    out_path = pdf_path.resolve() if pdf_path else md_path.with_suffix(".pdf")
    fonts = _register_fonts()
    styles = _build_styles(fonts)

    page_w, _ = A4
    margin = 16 * mm
    avail_w = page_w - (2 * margin)

    raw_lines = md_path.read_text(encoding="utf-8").splitlines()
    story: list[Any] = []
    doc_title = md_path.stem

    i = 0
    in_header_meta = False
    while i < len(raw_lines):
        line = raw_lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"-{3,}|\*{3,}", stripped):
            in_header_meta = False
            story.append(Spacer(1, 2.5 * mm))
            story.append(HRFlowable(width="100%", thickness=0.6, color=BORDER_LIGHT))
            story.append(Spacer(1, 2.5 * mm))
            i += 1
            continue

        # H1 Title
        if stripped.startswith("# ") and not stripped.startswith("## "):
            title_txt = stripped[2:].strip()
            doc_title = title_txt
            story.append(Paragraph("CONFIDENTIAL BRIEFING — PASSIVE-FIRST PUBLIC OSINT", styles["kicker"]))
            story.append(Paragraph(_format_inline(title_txt), styles["title"]))
            story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY))
            story.append(Spacer(1, 3 * mm))
            in_header_meta = True
            i += 1
            continue

        # H2 Section Heading
        if stripped.startswith("## "):
            in_header_meta = False
            heading = Paragraph(_format_inline(stripped[3:].strip()), styles["h2"])
            bar = HRFlowable(width="100%", thickness=0.6, color=ACCENT_BLUE, spaceAfter=4)
            bar.keepWithNext = True
            story.append(heading)
            story.append(bar)
            i += 1
            continue

        # H3 Subheading
        if stripped.startswith("### "):
            in_header_meta = False
            story.append(Paragraph(_format_inline(stripped[4:].strip()), styles["h3"]))
            i += 1
            continue

        # Markdown Table
        if stripped.startswith("|") and "|" in stripped[1:]:
            in_header_meta = False
            tbl_lines: list[str] = []
            while i < len(raw_lines) and raw_lines[i].strip().startswith("|"):
                tbl_lines.append(raw_lines[i])
                i += 1
            tbl = _build_table_flowable(tbl_lines, styles, avail_w)
            if tbl is not None:
                sp_pre = Spacer(1, 1.5 * mm)
                sp_pre.keepWithNext = True
                story.append(sp_pre)
                story.append(tbl)
                story.append(Spacer(1, 3 * mm))
            continue

        # Blockquote / Callout
        if stripped.startswith(">"):
            in_header_meta = False
            q_lines: list[str] = []
            while i < len(raw_lines) and raw_lines[i].strip().startswith(">"):
                q_lines.append(raw_lines[i])
                i += 1
            story.append(Spacer(1, 1.5 * mm))
            story.append(_build_callout(q_lines, styles, avail_w))
            story.append(Spacer(1, 3 * mm))
            continue

        # Bulleted list (top-level or nested)
        bullet_m = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if bullet_m:
            indent_len = len(bullet_m.group(1))
            content = bullet_m.group(2).strip()
            if in_header_meta and indent_len == 0:
                story.append(Paragraph(f"• {_format_inline(content)}", styles["meta"]))
            elif indent_len >= 2:
                story.append(Paragraph(f"◦  {_format_inline(content)}", styles["subbullet"]))
            else:
                story.append(Paragraph(f"•  {_format_inline(content)}", styles["bullet"]))
            i += 1
            continue

        # Numbered list
        num_m = re.match(r"^(\s*)(\d+\.)\s+(.*)$", line)
        if num_m:
            in_header_meta = False
            num_lbl = num_m.group(2)
            content = num_m.group(3).strip()
            story.append(Paragraph(f"<b>{num_lbl}</b>  {_format_inline(content)}", styles["bullet"]))
            i += 1
            continue

        # Regular paragraph
        in_header_meta = False
        story.append(Paragraph(_format_inline(stripped), styles["body"]))
        i += 1

    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=doc_title,
        author="OpenOSINT + Spokesperson Profiler",
    )

    def _canvas_maker(*args: Any, **kwargs: Any) -> NumberedCanvas:
        return NumberedCanvas(*args, doc_title=doc_title, font_name=fonts[0], **kwargs)

    doc.build(story, canvasmaker=_canvas_maker)
    return out_path


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: export_dossier_pdf.py <input.md> [output.pdf]", file=sys.stderr)
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) >= 3 else None
    if not src.exists():
        print(f"Error: file not found: {src}", file=sys.stderr)
        sys.exit(1)
    out = convert_md_to_pdf(src, dst)
    print(f"PDF generated: {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
