import html
import json
import re
import time
from pathlib import Path

import fitz
from deep_translator import GoogleTranslator


SOURCE_PDF = Path(r"D:\Program Files\Desktop\synchronized-breathing-in-anion-derived-interphases.pdf")
OUT_DIR = Path(r"D:\Claude Code WorkField\Codex-work-feild\translated_paper")
BLOCKS_JSON = OUT_DIR / "blocks.json"
TRANSLATIONS_JSON = OUT_DIR / "translations.formatted.json"
OUTPUT_PDF = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文按格式要求.pdf"
OUTPUT_MD = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文按格式要求.md"

SONG = Path(r"C:\Windows\Fonts\simsun.ttc")
TIMES = Path(r"C:\Windows\Fonts\times.ttf")


REFERENCE_START_ID = 108
FIGURE_CAPTION_IDS = {25, 45, 54, 76}
KEEP_ENGLISH_IDS = set(range(81, 108)) | set(range(108, 143))


TERM_REPLACEMENTS = {
    "\x00": "",
    "\u200b": "",
    "\ufeff": "",
    "Ra hman": "Rahman",
    "阴离子衍生间期": "阴离子衍生界面相",
    "阴离子衍生的中间相": "阴离子衍生界面相",
    "溶剂衍生的中间相": "溶剂衍生界面相",
    "阴离子衍生的界面相": "阴离子衍生界面相",
    "阴离子衍生的界面": "阴离子衍生界面相",
    "溶剂衍生的界面": "溶剂衍生界面相",
    "中间相": "界面相",
    "间期": "界面相",
    "锂金属电池": "Lithium metal batteries",
    "锂离子电池": "Li-ion batteries",
    "固体电解质界面": "solid electrolyte interphase",
    "阴极电解质界面": "cathode electrolyte interphase",
    "界面相呼吸": "interphase breathing",
    "X 射线": "X-ray",
    "同步辐射": "synchrotron",
}


def normalize_source(text: str) -> str:
    text = text.replace("\u0001", " - ")
    text = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    return re.sub(r"\s{2,}", " ", text).strip()


def polish(text: str) -> str:
    for old, new in TERM_REPLACEMENTS.items():
        text = text.replace(old, new)
    return text


def is_reference(block: dict) -> bool:
    text = block["text"].lstrip()
    return block["id"] >= REFERENCE_START_ID or bool(re.match(r"^\(\d+\)", text))


def is_header_footer(block: dict) -> bool:
    text = normalize_source(block["text"])
    return (
        "ACS Energy Letters" in text
        or "http://pubs.acs.org" in text
        or "https://doi.org/" in text
        or bool(re.fullmatch(r"ACS Energy Lett\. 2025.*\d{4}", text))
    )


def is_figure_caption(block: dict) -> bool:
    return block["id"] in FIGURE_CAPTION_IDS or block["text"].lstrip().startswith(("Figure ", "Fig. "))


def should_keep_english(block: dict) -> bool:
    return block["id"] in KEEP_ENGLISH_IDS or is_reference(block) or is_header_footer(block)


def translate_blocks(blocks):
    if TRANSLATIONS_JSON.exists():
        translations = json.loads(TRANSLATIONS_JSON.read_text(encoding="utf-8"))
    else:
        translations = {}

    translator = GoogleTranslator(source="en", target="zh-CN")
    for block in blocks:
        key = str(block["id"])
        if key in translations:
            continue

        source = normalize_source(block["text"])
        if should_keep_english(block):
            translated = source
        else:
            last_error = None
            for attempt in range(4):
                try:
                    translated = translator.translate(source)
                    break
                except Exception as exc:
                    last_error = exc
                    time.sleep(1.5 * (attempt + 1))
            else:
                raise RuntimeError(f"Failed to translate block {key}: {last_error}") from last_error
            translated = polish(translated)

        translations[key] = {
            "page": block["page"],
            "source": source,
            "translation": translated,
            "kept_english": should_keep_english(block),
        }
        TRANSLATIONS_JSON.write_text(json.dumps(translations, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"prepared {key}/{len(blocks)} page {block['page']}")
        time.sleep(0.1)
    return translations


def font_size_for(block: dict) -> float:
    if block["id"] == 1:
        return 16.0
    if block["id"] == 2:
        return 9.0
    if is_header_footer(block):
        return 6.5
    if is_reference(block):
        return 9.0  # 小五
    if is_figure_caption(block):
        return 9.0  # 小五
    if block["text"].lstrip().startswith("■"):
        return 13.0
    return 12.0  # 小四


def rect_for(block: dict, page_rect: fitz.Rect) -> fitz.Rect:
    x0, y0, x1, y1 = block["bbox"]
    rect = fitz.Rect(x0 - 0.8, y0 - 0.8, x1 + 0.8, y1 + 0.8)
    if not (is_reference(block) or is_figure_caption(block) or is_header_footer(block)):
        rect.y1 += 2.5
    return rect & page_rect


def html_text(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(
        r"([A-Za-z][A-Za-z0-9α-ωΑ-ΩβγδμνπσΩ./+\-−–—:,;(){}\[\]%]*[A-Za-z0-9)])",
        r'<span class="en">\1</span>',
        escaped,
    )
    escaped = escaped.replace("\n", "<br/>")
    return f"<div>{escaped}</div>"


def insert_plain_times(page, rect, text, size, align=fitz.TEXT_ALIGN_LEFT):
    clean = text.replace("\r", " ")
    fontsize = size
    while fontsize >= 4.6:
        rc = page.insert_textbox(
            rect,
            clean,
            fontname="timesnewroman",
            fontfile=str(TIMES),
            fontsize=fontsize,
            color=(0, 0, 0),
            align=align,
            overlay=True,
        )
        if rc >= 0:
            return
        page.draw_rect(rect, color=None, fill=(1, 1, 1), overlay=True)
        fontsize -= 0.35
    page.insert_textbox(
        rect,
        clean,
        fontname="timesnewroman",
        fontfile=str(TIMES),
        fontsize=4.6,
        color=(0, 0, 0),
        align=align,
        overlay=True,
    )


def insert_html(page, rect, text, size, align="left", keep_english=False):
    if keep_english:
        insert_plain_times(
            page,
            rect,
            text,
            size,
            align=fitz.TEXT_ALIGN_CENTER if align == "center" else fitz.TEXT_ALIGN_LEFT,
        )
        return

    line_height = 1.15 if size >= 12 else 1.08
    css = f"""
    @font-face {{ font-family: SimSun; src: url('{SONG.as_posix()}'); }}
    @font-face {{ font-family: TimesNewRoman; src: url('{TIMES.as_posix()}'); }}
    div {{
        font-family: SimSun;
        font-size: {size}pt;
        line-height: {line_height};
        text-align: {align};
        color: #111111;
    }}
    .en {{ font-family: TimesNewRoman; }}
    """
    spare, scale = page.insert_htmlbox(
        rect,
        html_text(text),
        css=css,
        scale_low=0.58,
        overlay=True,
    )
    if spare < 0:
        smaller = max(size * max(scale, 0.58) * 0.96, 5.2)
        css = css.replace(f"font-size: {size}pt", f"font-size: {smaller}pt")
        page.draw_rect(rect, color=None, fill=(1, 1, 1), overlay=True)
        page.insert_htmlbox(rect, html_text(text), css=css, scale_low=0.42, overlay=True)


def build_pdf(blocks, translations):
    source_doc = fitz.open(str(SOURCE_PDF))
    doc = fitz.open()
    by_page = {}
    for block in blocks:
        by_page.setdefault(block["page"] - 1, []).append(block)

    for page_index, source_page in enumerate(source_doc):
        page = doc.new_page(width=source_page.rect.width, height=source_page.rect.height)
        pix = source_page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        page.insert_image(page.rect, pixmap=pix, keep_proportion=False)

        blocks_on_page = by_page.get(page_index, [])
        for block in blocks_on_page:
            page.draw_rect(rect_for(block, page.rect), color=None, fill=(1, 1, 1), overlay=True)

        for block in blocks_on_page:
            translation = translations[str(block["id"])]["translation"]
            align = "center" if block["id"] == 1 else "left"
            insert_html(
                page,
                rect_for(block, page.rect),
                translation,
                font_size_for(block),
                align=align,
                keep_english=translations[str(block["id"])].get("kept_english", False),
            )

    doc.save(str(OUTPUT_PDF), garbage=4, deflate=True)
    doc.close()
    source_doc.close()


def build_markdown(blocks, translations):
    lines = [
        "# 阴离子衍生界面相的同步呼吸",
        "",
        "> 参考文献、作者信息和页眉页脚按要求保留英文。",
        "",
    ]
    page = None
    for block in blocks:
        if block["page"] != page:
            page = block["page"]
            lines.extend(["", f"## 第 {page} 页", ""])
        lines.append(translations[str(block["id"])]["translation"])
        lines.append("")
    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")


def main():
    blocks = json.loads(BLOCKS_JSON.read_text(encoding="utf-8"))
    translations = translate_blocks(blocks)
    build_pdf(blocks, translations)
    build_markdown(blocks, translations)
    print(f"PDF: {OUTPUT_PDF}")
    print(f"Markdown: {OUTPUT_MD}")


if __name__ == "__main__":
    main()
