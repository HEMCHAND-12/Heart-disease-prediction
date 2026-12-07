"""Optional Word export of refreshed Markdown text and tables; no model fitting."""
from __future__ import annotations

import argparse
from pathlib import Path


def export(source, output):
    try:
        from docx import Document
        from docx.enum.section import WD_ORIENT
        from docx.oxml import OxmlElement
        from docx.shared import Cm, Pt
    except ImportError as error:
        raise RuntimeError("Word export requires optional python-docx. Install with: python -m pip install python-docx") from error
    document = Document()
    section = document.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = Cm(29.7), Cm(21)
    section.left_margin = section.right_margin = Cm(1.2)
    section.top_margin = section.bottom_margin = Cm(1.2)
    document.styles["Normal"].font.name = "Arial"
    document.styles["Normal"].font.size = Pt(9)
    lines = source.read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].startswith("|"):
                if set(lines[i].replace("|", "").replace(" ", "")) - set("-:"):
                    table_lines.append([cell.strip().replace("`", "") for cell in lines[i].strip("|").split("|")])
                i += 1
            if table_lines:
                table = document.add_table(rows=0, cols=max(map(len, table_lines)))
                table.style = "Table Grid"
                for row_number, cells in enumerate(table_lines):
                    row = table.add_row()
                    if row_number == 0:
                        row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
                    for cell, value in zip(row.cells, cells, strict=False):
                        cell.text = value
                        for paragraph in cell.paragraphs:
                            for run in paragraph.runs:
                                run.font.size = Pt(7)
            continue
        if line.startswith("#"):
            depth = len(line) - len(line.lstrip("#"))
            document.add_heading(line.lstrip("# "), level=min(depth, 9))
        elif line and not line.startswith("<!--"):
            document.add_paragraph(line.replace("`", ""))
        i += 1
    output.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(output))
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("docs/final_report.md"))
    parser.add_argument("--output", type=Path, default=Path("docs/export/final_report.docx"))
    args = parser.parse_args()
    try:
        print(export(args.source, args.output))
    except RuntimeError as error:
        parser.exit(2, str(error) + "\n")
