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
TRANSLATIONS_JSON = OUT_DIR / "translations.json"
OUTPUT_PDF = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文保留版式.pdf"
OUTPUT_MD = OUT_DIR / "synchronized-breathing-in-anion-derived-interphases_中文译文.md"
FONT = Path(r"C:\Windows\Fonts\NotoSansSC-VF.ttf")


def normalize_text(text: str) -> str:
    text = text.replace("\u0001", " - ")
    text = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", text)
    text = re.sub(r"\s*\n\s*", " ", text)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()


def should_skip_translation(text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return True
    if re.fullmatch(r"[\d\s.,;:(){}\[\]/+\-=<>%°−–—·•|]+", stripped):
        return True
    return False


def polish_translation(text: str) -> str:
    replacements = {
        "\x00": "",
        "\u200b": "",
        "\ufeff": "",
        "Ra hman": "Rahman",
        "阴离子衍生间期": "阴离子衍生界面相",
        "阴离子衍生的中间相": "阴离子衍生界面相",
        "溶剂衍生的中间相": "溶剂衍生界面相",
        "阴离子衍生的界面相": "阴离子衍生界面相",
        "溶剂衍生的界面相": "溶剂衍生界面相",
        "阴离子衍生的界面": "阴离子衍生界面相",
        "溶剂衍生的界面": "溶剂衍生界面相",
        "中间相": "界面相",
        "间期": "界面相",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text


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

        source = normalize_text(block["text"])
        if should_skip_translation(source):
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

        translated = polish_translation(translated)
        translations[key] = {
            "page": block["page"],
            "source": source,
            "translation": translated,
        }
        TRANSLATIONS_JSON.write_text(json.dumps(translations, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"translated {key}/{len(blocks)} page {block['page']}")
        time.sleep(0.15)

    return translations


def block_font_size(block, text):
    size = float(block.get("size") or 8)
    source = block.get("text", "")
    if block["page"] == 1 and block["id"] == 1:
        return min(size * 1.05, 18)
    if source.startswith("ABSTRACT"):
        return min(size * 0.83, 7.6)
    if len(text) > 500:
        return min(size * 0.78, 7.2)
    return min(size * 0.9, 8.6)


def fit_textbox(page, rect, text, base_size, align=fitz.TEXT_ALIGN_LEFT):
    clean = text.replace("\r", " ").replace("\n", " ")
    clean = re.sub(r"\s{2,}", " ", clean).strip()
    if not clean:
        return

    fontsize = max(min(base_size, 14), 3.8)
    min_size = 3.4
    while fontsize >= min_size:
        rc = page.insert_textbox(
            rect,
            clean,
            fontname="noto",
            fontfile=str(FONT),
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
        fontname="noto",
        fontfile=str(FONT),
        fontsize=min_size,
        color=(0, 0, 0),
        align=align,
        overlay=True,
    )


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

        for block in by_page.get(page_index, []):
            x0, y0, x1, y1 = block["bbox"]
            rect = fitz.Rect(x0 - 0.8, y0 - 0.8, x1 + 0.8, y1 + 0.8)
            rect &= page.rect
            page.draw_rect(rect, color=None, fill=(1, 1, 1), overlay=True)

        for block in by_page.get(page_index, []):
            translated = polish_translation(translations[str(block["id"])]["translation"])
            x0, y0, x1, y1 = block["bbox"]
            rect = fitz.Rect(x0 - 0.2, y0 - 0.3, x1 + 0.2, y1 + 0.3) & page.rect
            size = block_font_size(block, translated)
            align = fitz.TEXT_ALIGN_CENTER if block["id"] == 1 else fitz.TEXT_ALIGN_LEFT
            fit_textbox(page, rect, translated, size, align=align)

    doc.save(str(OUTPUT_PDF), garbage=4, deflate=True)
    doc.close()
    source_doc.close()


def build_markdown(blocks, translations):
    lines = [
        "# 阴离子衍生界面中的同步呼吸",
        "",
        "> 该 Markdown 文件按 PDF 页面和文本块导出，便于校对。正式版式文件见同目录 PDF。",
        "",
    ]
    current_page = None
    for block in blocks:
        if block["page"] != current_page:
            current_page = block["page"]
            lines.extend(["", f"## 第 {current_page} 页", ""])
        lines.append(polish_translation(translations[str(block["id"])]["translation"]))
        lines.append("")
    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    blocks = json.loads(BLOCKS_JSON.read_text(encoding="utf-8"))
    translations = translate_blocks(blocks)
    build_pdf(blocks, translations)
    build_markdown(blocks, translations)
    print(f"PDF: {OUTPUT_PDF}")
    print(f"Markdown: {OUTPUT_MD}")


if __name__ == "__main__":
    main()
