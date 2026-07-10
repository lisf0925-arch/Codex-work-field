import json
import re
from pathlib import Path

import fitz
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


BASE = Path(r"D:\Claude Code WorkField\Codex-work-feild\translated_paper")
SOURCE_PDF = Path(r"D:\Program Files\Desktop\synchronized-breathing-in-anion-derived-interphases.pdf")
BLOCKS_JSON = BASE / "blocks.json"
TRANSLATIONS_JSON = BASE / "translations.formatted.json"
OUTPUT = BASE / "synchronized-breathing-in-anion-derived-interphases_仅正文翻译_可编辑优化版.docx"
FIG_DIR = BASE / "body_only_word_figures"


FIGURE_CLIPS = {
    25: (2, (51.5, 60.4, 555.5, 380.4)),
    45: (4, (140.3, 60.4, 466.6, 374.8)),
    54: (5, (61.9, 60.4, 545.0, 325.4)),
    76: (7, (153.4, 60.4, 453.5, 272.1)),
}

BODY_IDS = set(range(5, 25)) | set(range(29, 37)) | {40, 41, 42, 43, 44} | set(range(49, 54)) | set(range(58, 65)) | set(range(68, 76)) | {80}
CAPTION_IDS = set(FIGURE_CLIPS)
AUTHOR_INFO_IDS = set(range(81, 108))
REFERENCE_IDS = set(range(108, 140))

SKIP_IDS = {
    4, 11, 12, 13, 14, 15, 16, 17, 18,
    26, 27, 28, 37, 38, 39, 46, 47, 48,
    55, 56, 57, 65, 66, 67, 77, 78, 79,
    112, 113, 114, 140, 141, 142,
}

MANUAL_BODY_HEADINGS = {
    23: "溶剂衍生 SEI",
    41: "不同充电状态下的 FSI 衍生 SEI",
    42: None,
    68: "FSI 形成界面相的动态呼吸",
    69: None,
}


def normalize_text(text):
    text = text.replace("\u0001", " - ")
    text = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


def clean_translation(text, block_id):
    text = text.replace("\x00", "").replace("\u200b", "")
    if block_id == 5:
        text = re.sub(r"\s+L\s*$", "", text)
    if block_id == 6 and text.startswith("ithium metal batteries"):
        text = "Lithium metal batteries" + text[len("ithium metal batteries"):]
    if block_id == 6 and text.startswith("Lithium metal batteries"):
        text = text.replace("Lithium metal batteries", "锂金属电池", 1)
    replacements = {
        "Lithium metal batteries的": "锂金属电池的",
        "Lithium metal batteries": "锂金属电池",
        "Li-ion batteries": "锂离子电池",
        "X-ray": "X 射线",
        "相间呼吸": "界面相呼吸",
        "阴离子衍生的界面": "阴离子衍生界面相",
        "阴离子衍生界面相相": "阴离子衍生界面相",
        "界面的厚度": "界面相的厚度",
        "显着": "显著",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.strip()


def set_run_font(run, size_pt, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:eastAsia"), "SimSun")


def add_paragraph(doc, text, size=12, bold=False, italic=False, align=None, first_indent=False, before=0, after=4, line_spacing=1.15):
    if not text:
        return None
    paragraph = doc.add_paragraph()
    if align is not None:
        paragraph.alignment = align
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.line_spacing = line_spacing
    if first_indent:
        paragraph.paragraph_format.first_line_indent = Pt(size * 2)
    run = paragraph.add_run(text)
    set_run_font(run, size, bold=bold, italic=italic)
    return paragraph


def add_label(doc, text):
    add_paragraph(doc, text, size=13, bold=True, before=10, after=4)


def add_picture(doc, image_path, width_inches):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(8)
    paragraph.paragraph_format.space_after = Pt(3)
    paragraph.add_run().add_picture(str(image_path), width=Inches(width_inches))


def crop_figures():
    FIG_DIR.mkdir(exist_ok=True)
    pdf = fitz.open(str(SOURCE_PDF))
    paths = {}
    for caption_id, (page_no, bbox) in FIGURE_CLIPS.items():
        pix = pdf[page_no - 1].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*bbox), alpha=False)
        path = FIG_DIR / f"figure_{caption_id}.png"
        pix.save(str(path))
        paths[caption_id] = path
    pdf.close()
    return paths


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)
    styles = doc.styles
    styles["Normal"].font.name = "Times New Roman"
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")


def add_author_info_section(doc, blocks):
    add_label(doc, "AUTHOR INFORMATION")
    for block in blocks:
        block_id = int(block["id"])
        if block_id in AUTHOR_INFO_IDS:
            text = normalize_text(block["text"])
            if text.startswith("Notes "):
                add_label(doc, "Notes / ACKNOWLEDGMENTS")
                text = text.replace("■", "\n■")
            add_paragraph(doc, text, size=10, after=2, line_spacing=1.05)


def add_references_section(doc, blocks):
    doc.add_section(WD_SECTION.NEW_PAGE)
    add_label(doc, "REFERENCES")
    for block in blocks:
        block_id = int(block["id"])
        if block_id in REFERENCE_IDS:
            text = normalize_text(block["text"])
            add_paragraph(doc, text, size=9, after=2, line_spacing=1.0)


def main():
    blocks = json.loads(BLOCKS_JSON.read_text(encoding="utf-8"))
    translations = json.loads(TRANSLATIONS_JSON.read_text(encoding="utf-8"))
    figures = crop_figures()

    doc = Document()
    configure_document(doc)

    title = normalize_text(blocks[0]["text"])
    authors = normalize_text(blocks[1]["text"])
    citation = normalize_text(blocks[2]["text"])
    add_paragraph(doc, title, size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)
    add_paragraph(doc, authors, size=10, align=WD_ALIGN_PARAGRAPH.CENTER, after=4, line_spacing=1.05)
    add_paragraph(doc, citation, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)

    add_label(doc, "ABSTRACT")
    abstract = clean_translation(translations["5"]["translation"], 5)
    abstract = re.sub(r"^摘要[:：]\s*", "", abstract)
    add_paragraph(doc, abstract, size=12, first_indent=True, after=8)

    add_label(doc, "正文")
    for block in blocks:
        block_id = int(block["id"])
        if block_id in SKIP_IDS or block_id in {1, 2, 3, 5}:
            continue

        if block_id in MANUAL_BODY_HEADINGS:
            heading = MANUAL_BODY_HEADINGS[block_id]
            if heading:
                add_label(doc, heading)
            continue

        if block_id in CAPTION_IDS:
            width = 6.25 if block_id in {25, 54} else 4.9
            add_picture(doc, figures[block_id], width)
            caption = normalize_text(block["text"])
            add_paragraph(doc, caption, size=9, italic=True, after=8, line_spacing=1.05)
            continue

        if block_id in AUTHOR_INFO_IDS or block_id in REFERENCE_IDS:
            continue

        if block_id in BODY_IDS:
            text = clean_translation(translations[str(block_id)]["translation"], block_id)
            add_paragraph(doc, text, size=12, first_indent=True)

    add_author_info_section(doc, blocks)
    add_references_section(doc, blocks)

    doc.save(str(OUTPUT))
    print(OUTPUT)


if __name__ == "__main__":
    main()
