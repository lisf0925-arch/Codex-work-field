import json
import re
from pathlib import Path

import fitz
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


BASE = Path(r"D:\Claude Code WorkField\Codex-work-feild\translated_paper")
SOURCE_PDF = Path(r"D:\Program Files\Desktop\synchronized-breathing-in-anion-derived-interphases.pdf")
BLOCKS_JSON = BASE / "blocks.json"
TRANSLATIONS_JSON = BASE / "translations.formatted.json"
OUTPUT = BASE / "synchronized-breathing-in-anion-derived-interphases_中文按格式要求_可编辑标注版.docx"
FIG_DIR = BASE / "editable_word_figures"


FIGURE_CLIPS = {
    25: (2, (51.5, 60.4, 555.5, 380.4)),
    45: (4, (140.3, 60.4, 466.6, 374.8)),
    54: (5, (61.9, 60.4, 545.0, 325.4)),
    76: (7, (153.4, 60.4, 453.5, 272.1)),
}
TOC_CLIP = (1, (361.5, 267.1, 555.4, 365.3))

SKIP_IDS = {
    4,  # article recommendation / supporting info widgets
    77, 78, 79,
    112, 113, 114,
    140, 141, 142,
}


def set_run_font(run, size_pt, bold=False):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:eastAsia"), "SimSun")


def add_text_paragraph(doc, text, size=12, bold=False, align=None, first_indent=False):
    text = re.sub(r"\s+\n", "\n", text).strip()
    if not text:
        return None
    paragraph = doc.add_paragraph()
    if align is not None:
        paragraph.alignment = align
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.line_spacing = 1.15
    if first_indent:
        paragraph.paragraph_format.first_line_indent = Pt(size * 2)
    run = paragraph.add_run(text)
    set_run_font(run, size, bold=bold)
    return paragraph


def add_heading(doc, text, size=14):
    return add_text_paragraph(doc, text.replace("■", "").strip(), size=size, bold=True)


def add_picture(doc, path, width_inches=6.2):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(3)
    run = paragraph.add_run()
    run.add_picture(str(path), width=Inches(width_inches))


def crop_figures():
    FIG_DIR.mkdir(exist_ok=True)
    pdf = fitz.open(str(SOURCE_PDF))
    paths = {}

    toc_page, toc_bbox = TOC_CLIP
    pix = pdf[toc_page - 1].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*toc_bbox), alpha=False)
    toc_path = FIG_DIR / "toc_graphic.png"
    pix.save(str(toc_path))
    paths["toc"] = toc_path

    for caption_id, (page_no, bbox) in FIGURE_CLIPS.items():
        pix = pdf[page_no - 1].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*bbox), alpha=False)
        path = FIG_DIR / f"figure_{caption_id}.png"
        pix.save(str(path))
        paths[caption_id] = path

    pdf.close()
    return paths


def is_reference(block_id):
    return block_id >= 108


def is_caption(block_id):
    return block_id in FIGURE_CLIPS


def is_section_heading(text):
    return text.strip().startswith("■")


def main():
    blocks = json.loads(BLOCKS_JSON.read_text(encoding="utf-8"))
    translations = json.loads(TRANSLATIONS_JSON.read_text(encoding="utf-8"))
    figures = crop_figures()

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.72)
    section.right_margin = Inches(0.72)

    styles = doc.styles
    styles["Normal"].font.name = "Times New Roman"
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")

    for block in blocks:
        block_id = int(block["id"])
        if block_id in SKIP_IDS:
            continue
        text = translations[str(block_id)]["translation"].strip()

        if block_id == 1:
            add_text_paragraph(doc, text, size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
            continue
        if block_id == 2:
            add_text_paragraph(doc, text, size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
            continue
        if block_id == 3:
            add_text_paragraph(doc, text, size=9, align=WD_ALIGN_PARAGRAPH.CENTER)
            add_picture(doc, figures["toc"], width_inches=2.3)
            continue
        if is_caption(block_id):
            add_picture(doc, figures[block_id], width_inches=6.2 if block_id in {25, 54} else 4.8)
            add_text_paragraph(doc, text, size=9, bold=False)
            continue
        if is_section_heading(block["text"]):
            add_heading(doc, text, size=13)
            continue
        if block_id == 5:
            add_text_paragraph(doc, text, size=12, bold=False)
            continue
        if is_reference(block_id):
            add_text_paragraph(doc, text, size=9)
            continue
        if 81 <= block_id <= 107:
            add_text_paragraph(doc, text, size=10)
            continue

        add_text_paragraph(doc, text, size=12, first_indent=True)

    doc.save(str(OUTPUT))
    print(OUTPUT)


if __name__ == "__main__":
    main()
