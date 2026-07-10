from pathlib import Path

import fitz
from docx import Document
from docx.enum.section import WD_SECTION
from docx.shared import Inches, Mm


OUT_DIR = Path(r"D:\Claude Code WorkField\Codex-work-feild\translated_paper")
PDF = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文按格式要求.pdf"
DOCX = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文按格式要求_版式固定.docx"
PAGE_DIR = OUT_DIR / "word_page_images"


def clear_paragraph_spacing(paragraph):
    paragraph.paragraph_format.space_before = 0
    paragraph.paragraph_format.space_after = 0
    paragraph.paragraph_format.line_spacing = 1


def main():
    PAGE_DIR.mkdir(exist_ok=True)
    pdf = fitz.open(str(PDF))
    doc = Document()

    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(0)
    section.bottom_margin = Mm(0)
    section.left_margin = Mm(0)
    section.right_margin = Mm(0)

    for index, page in enumerate(pdf):
        if index > 0:
            section = doc.add_section(WD_SECTION.NEW_PAGE)
            section.page_width = Mm(210)
            section.page_height = Mm(297)
            section.top_margin = Mm(0)
            section.bottom_margin = Mm(0)
            section.left_margin = Mm(0)
            section.right_margin = Mm(0)

        pix = page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5), alpha=False)
        image_path = PAGE_DIR / f"page_{index + 1:02d}.png"
        pix.save(str(image_path))

        paragraph = doc.add_paragraph()
        clear_paragraph_spacing(paragraph)
        run = paragraph.add_run()
        run.add_picture(str(image_path), width=Mm(210), height=Mm(297))

    doc.save(str(DOCX))
    pdf.close()
    print(DOCX)


if __name__ == "__main__":
    main()
