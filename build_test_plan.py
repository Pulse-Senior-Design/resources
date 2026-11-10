#!/usr/bin/env python3
"""Rebuild Test_Plan.pdf from Test_Plan.md with the earlier Pulse report style."""
from html import escape
from pathlib import Path
import re

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Test_Plan.md"
OUTPUT = ROOT / "Test_Plan.pdf"
INK = HexColor("#1d2936")
WIDTH = 516


def inline(value):
    tokens = []

    def hold(text):
        tokens.append(text)
        return f"ZZTOKEN{len(tokens)-1}ZZ"

    value = re.sub(
        r"`([^`]+)`",
        lambda match: hold('<font name="Courier" size="7">' + escape(match[1]) + "</font>"),
        value,
    )
    value = escape(value)
    value = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", value)
    for index, text in enumerate(tokens):
        value = value.replace(f"ZZTOKEN{index}ZZ", text)
    return value.replace("  ", " ")


BODY = ParagraphStyle(
    "body", fontName="Times-Roman", fontSize=9.7, leading=12.5,
    spaceAfter=6, textColor=INK,
)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8.15, leading=10, spaceAfter=0)
HEAD = ParagraphStyle("head", parent=SMALL, fontName="Times-Bold", textColor=white)
TITLE = ParagraphStyle(
    "title", parent=BODY, fontName="Times-Bold", fontSize=17,
    leading=20, spaceAfter=9, keepWithNext=True,
)
SECTION = ParagraphStyle(
    "section", parent=BODY, fontName="Times-Bold", fontSize=11.4,
    leading=14, spaceBefore=9, spaceAfter=5, keepWithNext=True,
)


def split_row(line):
    cells, part, code = [], [], False
    for char in line.strip().strip("|"):
        if char == "`":
            code = not code
        if char == "|" and not code:
            cells.append("".join(part).strip())
            part = []
        else:
            part.append(char)
    cells.append("".join(part).strip())
    return cells


def make_table(rows):
    headers = rows[0]
    if headers == ["ID", "Description", "Steps", "Expected Result", "Status"]:
        widths = [52, 95, 170, 153, 46]
        cell_style = ParagraphStyle("cases", parent=SMALL, fontSize=8, leading=9.7)
        pad = 4.2
    elif len(headers) == 4:
        widths = [82, 170, 105, 159]
        cell_style = SMALL
        pad = 4
    elif len(headers) == 3:
        widths = [130, 170, 216] if headers[0] != "Layer" else [138, 92, 286]
        cell_style = SMALL
        pad = 4
    else:
        widths = [WIDTH / len(headers)] * len(headers)
        cell_style = SMALL
        pad = 4
    cells = [
        [Paragraph(inline(cell), HEAD if index == 0 else cell_style) for cell in row]
        for index, row in enumerate(rows)
    ]
    table = Table(cells, colWidths=widths, repeatRows=1, hAlign="LEFT", splitByRow=1)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BACKGROUND", (0, 0), (-1, 0), INK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#f5f7f9")]),
        ("LINEBELOW", (0, 1), (-1, -1), 0.25, HexColor("#ccd3da")),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad),
    ]))
    return table


def parse():
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    story = []
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
            continue
        if line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                cells = split_row(lines[index])
                if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                    rows.append(cells)
                index += 1
            if any(len(row) != len(rows[0]) for row in rows):
                raise ValueError("Inconsistent Markdown table")
            story.extend([make_table(rows), Spacer(1, 5)])
            continue
        if line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), TITLE))
        elif line.startswith("## "):
            story.append(Paragraph(inline(line[3:]), SECTION))
        elif line.startswith(("**Team:**", "**Advisor:**", "**Course:**", "**Version:**", "**Baseline:**")):
            metadata = ParagraphStyle("metadata", parent=BODY, spaceAfter=1)
            story.append(Paragraph(inline(line), metadata))
        else:
            paragraph = [line]
            index += 1
            while index < len(lines) and lines[index].strip() and not lines[index].startswith(("#", "|")):
                paragraph.append(lines[index].strip())
                index += 1
            story.append(KeepTogether([Paragraph(inline(" ".join(paragraph)), BODY)]))
            continue
        index += 1
    return story


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(HexColor("#ccd3da"))
    canvas.line(48, 42, 564, 42)
    canvas.setFont("Times-Roman", 8)
    canvas.setFillColor(INK)
    canvas.drawString(48, 29, "Pulse | Test and Validation Plan Draft")
    canvas.drawRightString(564, 29, str(doc.page))
    canvas.restoreState()


def main():
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=letter, leftMargin=48, rightMargin=48,
        topMargin=42, bottomMargin=55,
        title="Pulse - Test and Validation Plan Draft",
        author="Jacob Cohen; Sujal Choukse; Yatharth Bajaj",
    )
    doc.build(parse(), onFirstPage=footer, onLaterPages=footer)
    print(OUTPUT)


if __name__ == "__main__":
    main()
