from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR


W, H = 1600, 1000
FONT_DIR = Path("C:/Windows/Fonts")
FONT_MAIN = FONT_DIR / "msyh.ttc"
FONT_BOLD = FONT_DIR / "msyhbd.ttc"


def font(size, bold=False):
    fp = FONT_BOLD if bold and FONT_BOLD.exists() else FONT_MAIN
    return ImageFont.truetype(str(fp), size)


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(draw, text, fnt, max_width):
    lines = []
    for raw in text.split("\n"):
        if not raw:
            lines.append("")
            continue
        line = ""
        for ch in raw:
            test = line + ch
            if text_size(draw, test, fnt)[0] <= max_width:
                line = test
            else:
                if line:
                    lines.append(line)
                line = ch
        if line:
            lines.append(line)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_width, line_gap=8, align="left"):
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_width):
        lw, lh = text_size(draw, line, fnt)
        tx = x
        if align == "center":
            tx = x + (max_width - lw) / 2
        draw.text((tx, y), line, font=fnt, fill=fill)
        y += lh + line_gap
    return y


def arrow(draw, start, end, fill, width=5):
    draw.line([start, end], fill=fill, width=width)
    x1, y1 = start
    x2, y2 = end
    angle = math.atan2(y2 - y1, x2 - x1)
    head = 22
    pts = [
        (x2, y2),
        (x2 - head * math.cos(angle - math.pi / 7), y2 - head * math.sin(angle - math.pi / 7)),
        (x2 - head * math.cos(angle + math.pi / 7), y2 - head * math.sin(angle + math.pi / 7)),
    ]
    draw.polygon(pts, fill=fill)


def rounded_box(draw, box, fill, outline, radius=28, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def save_background_diagram(path):
    im = Image.new("RGB", (W, H), "#F7FAF9")
    d = ImageDraw.Draw(im)
    title = font(46, True)
    h2 = font(34, True)
    body = font(26)
    small = font(22)
    dark = "#1F2937"
    teal = "#0F766E"
    blue = "#2563EB"
    gold = "#D97706"
    gray = "#64748B"

    d.text((70, 52), "为什么要重新理解锂金属电池界面？", font=title, fill=dark)
    d.text((72, 112), "从“静态保护膜”转向“充放电中可响应的动态界面”", font=small, fill=gray)

    # Battery body
    rounded_box(d, (105, 245, 1460, 670), "#FFFFFF", "#D0DDD9", 42, 4)
    d.rectangle((180, 295, 410, 620), fill="#D6ECFF", outline="#2563EB", width=4)
    d.rectangle((1195, 295, 1390, 620), fill="#E9F6EC", outline="#0F766E", width=4)
    d.rectangle((420, 310, 1190, 605), fill="#F1F5F9", outline="#CBD5E1", width=2)
    d.rectangle((410, 295, 455, 620), fill="#FDE68A", outline="#D97706", width=3)
    d.rectangle((1150, 295, 1195, 620), fill="#FBCFE8", outline="#BE185D", width=3)
    d.text((205, 370), "Li 金属\n负极", font=h2, fill=blue)
    d.text((1232, 370), "NMC811\n正极", font=h2, fill=teal)
    d.text((705, 402), "电解液\n1.2 M LiFSI", font=h2, fill=dark)
    d.text((413, 635), "SEI", font=body, fill=gold)
    d.text((1148, 635), "CEI", font=body, fill="#BE185D")

    arrow(d, (580, 455), (820, 455), teal, 6)
    arrow(d, (980, 455), (740, 455), blue, 6)
    d.text((645, 485), "Li⁺ 迁移与副反应并存", font=small, fill=gray)

    callouts = [
        ((115, 735, 500, 900), "传统认识", "LiF、Li₂O 等晶态无机物\n被认为是稳定界面的核心。", teal),
        ((605, 735, 1000, 900), "论文问题", "无定形无机物是否才是\n阴离子衍生界面的主体？", blue),
        ((1090, 735, 1480, 900), "真实体系", "Li||NMC 全电池中，SEI 与 CEI\n可能通过电解液发生串扰。", gold),
    ]
    for box, head, txt, col in callouts:
        rounded_box(d, box, "#FFFFFF", "#D6E2E0", 24, 3)
        d.text((box[0] + 28, box[1] + 22), head, font=font(28, True), fill=col)
        draw_wrapped(d, (box[0] + 28, box[1] + 68), txt, small, dark, box[2] - box[0] - 56, 8)

    im.save(path, quality=95)


def save_method_diagram(path):
    im = Image.new("RGB", (W, H), "#F7FAF9")
    d = ImageDraw.Draw(im)
    dark = "#1F2937"
    gray = "#64748B"
    teal = "#0F766E"
    blue = "#2563EB"
    pink = "#BE185D"
    gold = "#D97706"
    d.text((70, 54), "研究方法：用两种模型电解液拆分成膜来源", font=font(46, True), fill=dark)
    d.text((72, 116), "同一 Li||NMC811 全电池平台，对比溶剂衍生与阴离子衍生界面", font=font(22), fill=gray)

    rounded_box(d, (92, 230, 705, 565), "#FFFFFF", "#CBD5E1", 34, 4)
    rounded_box(d, (895, 230, 1508, 565), "#FFFFFF", "#CBD5E1", 34, 4)
    d.text((140, 270), "DEE 对照体系", font=font(36, True), fill=blue)
    d.text((942, 270), "F5DEE 氟化体系", font=font(36, True), fill=teal)
    draw_wrapped(d, (140, 340), "溶剂化能力较强，界面更偏溶剂分解产物；晶态 LiH、LiF、Li₂O 信号更容易被看到。", font(25), dark, 500, 10)
    draw_wrapped(d, (942, 340), "氟化削弱溶剂化，促使 FSI⁻ 参与成膜；形成富含 N/O/S/F 的无定形无机网络。", font(25), dark, 500, 10)
    arrow(d, (710, 400), (890, 400), gold, 7)
    d.text((746, 430), "对照", font=font(24, True), fill=gold)

    rounded_box(d, (165, 665, 1435, 890), "#FFFFFF", "#D6E2E0", 36, 4)
    d.text((215, 704), "多技术证据链", font=font(34, True), fill=dark)
    methods = [
        ("XRD / WAXS", "晶态峰 + 低角无定形峰", blue),
        ("XAS", "N、O、F、S 局域电子结构", teal),
        ("PDF", "短程有序结构", gold),
        ("TEM / XPS", "厚度与表面价态", pink),
    ]
    x = 220
    for name, desc, col in methods:
        rounded_box(d, (x, 770, x + 260, 850), "#F8FAFC", col, 18, 3)
        d.text((x + 22, 783), name, font=font(24, True), fill=col)
        d.text((x + 22, 817), desc, font=font(17), fill=dark)
        x += 300
    im.save(path, quality=95)


def save_course_diagram(path):
    im = Image.new("RGB", (W, H), "#F7FAF9")
    d = ImageDraw.Draw(im)
    dark = "#1F2937"
    gray = "#64748B"
    teal = "#0F766E"
    blue = "#2563EB"
    gold = "#D97706"
    pink = "#BE185D"
    d.text((70, 54), "回到课程：界面不是边界，而是反应场", font=font(46, True), fill=dark)
    d.text((72, 116), "电位、组分、传质和表征共同决定电化学反应的可逆性", font=font(22), fill=gray)

    cx, cy = 800, 500
    d.ellipse((570, 300, 1030, 760), fill="#FFFFFF", outline="#CBD5E1", width=5)
    d.text((685, 445), "动态\n界面层", font=font(46, True), fill=dark, align="center")
    nodes = [
        ((130, 250, 475, 475), "界面热力学", "不同电位改变无定形组分的稳定性，决定沉积或溶解倾向。", teal),
        ((1125, 250, 1470, 475), "界面动力学", "SEI/CEI 改变 Li⁺ 通道与副反应速率，影响极化和效率。", blue),
        ((620, 760, 980, 940), "表征方法", "XRD 看长程有序；XAS/PDF 补上局域结构和无定形信息。", gold),
    ]
    for box, head, txt, col in nodes:
        rounded_box(d, box, "#FFFFFF", col, 28, 4)
        d.text((box[0] + 28, box[1] + 24), head, font=font(30, True), fill=col)
        draw_wrapped(d, (box[0] + 28, box[1] + 74), txt, font(22), dark, box[2] - box[0] - 56, 8)
    arrow(d, (480, 365), (590, 430), teal, 5)
    arrow(d, (1120, 365), (1010, 430), blue, 5)
    arrow(d, (800, 760), (800, 690), gold, 5)

    chain = ["电位变化", "组分重排", "界面厚度变化", "CE / 阻抗变化"]
    x = 180
    for i, c in enumerate(chain):
        rounded_box(d, (x, 615, x + 230, 690), "#EEF8F6", "#B8DAD4", 18, 2)
        d.text((x + 45, 637), c, font=font(24, True), fill=dark)
        if i < len(chain) - 1:
            arrow(d, (x + 238, 653), (x + 295, 653), pink, 4)
        x += 330
    im.save(path, quality=95)


def save_summary_diagram(path):
    im = Image.new("RGB", (W, H), "#F7FAF9")
    d = ImageDraw.Draw(im)
    dark = "#1F2937"
    gray = "#64748B"
    teal = "#0F766E"
    blue = "#2563EB"
    gold = "#D97706"
    pink = "#BE185D"
    d.text((70, 54), "总结：阴离子衍生界面的关键不是“硬”，而是“会呼吸”", font=font(42, True), fill=dark)
    d.text((72, 116), "背景、方法、发现和设计启示收束为一条主线", font=font(22), fill=gray)

    steps = [
        ("研究背景", "传统 LiF/Li₂O 叙事解释不了全电池中界面的动态变化。", blue),
        ("研究方法", "DEE 与 F5DEE 对照；XRD/WAXS、XAS、PDF、TEM/XPS 交叉验证。", teal),
        ("核心结论", "F5DEE 诱导的无定形 N/O/S/F 无机物驱动 SEI 与 CEI 同步呼吸。", pink),
        ("设计启示", "好的界面应可逆响应工作电位，同时避免副反应持续积累。", gold),
    ]
    y = 230
    for i, (head, txt, col) in enumerate(steps):
        rounded_box(d, (140, y, 1460, y + 135), "#FFFFFF", "#D6E2E0", 30, 3)
        d.ellipse((175, y + 35, 245, y + 105), fill=col)
        d.text((197, y + 50), str(i + 1), font=font(30, True), fill="#FFFFFF")
        d.text((280, y + 28), head, font=font(32, True), fill=col)
        draw_wrapped(d, (280, y + 76), txt, font(26), dark, 1080, 8)
        if i < len(steps) - 1:
            arrow(d, (800, y + 140), (800, y + 178), gray, 4)
        y += 175

    # Small synchronized breathing motif.
    d.text((1110, 805), "charge", font=font(20, True), fill=blue)
    d.text((1240, 805), "discharge", font=font(20, True), fill=teal)
    d.rectangle((1080, 850, 1195, 890), fill="#FDE68A", outline=gold)
    d.rectangle((1230, 860, 1345, 890), fill="#FDE68A", outline=gold)
    d.text((1098, 895), "SEI 厚", font=font(19), fill=dark)
    d.text((1245, 895), "SEI 薄", font=font(19), fill=dark)
    arrow(d, (1200, 870), (1225, 870), pink, 3)
    im.save(path, quality=95)


def make_board(images, labels, out_path):
    board = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(board)
    d.rounded_rectangle((15, 15, W - 15, H - 15), radius=34, outline="#D6E2E0", width=5)
    top = 60
    gap = 28
    cell_h = (H - 120 - gap) // len(images)
    for idx, src in enumerate(images):
        im = Image.open(src).convert("RGB")
        im.thumbnail((W - 150, cell_h - 52), Image.LANCZOS)
        x = (W - im.width) // 2
        y = top + idx * (cell_h + gap)
        board.paste(im, (x, y))
        if labels:
            d.text((75, y + im.height + 12), labels[idx], font=font(24, True), fill="#1F2937")
    board.save(out_path, quality=95)


def find_base():
    matches = list(Path("D:/Program Files/Desktop").glob("*/report_v2.pptx"))
    if not matches:
        raise FileNotFoundError("report_v2.pptx was not found under Desktop subfolders")
    return matches[0].parent


def rgb(hex_color):
    hex_color = hex_color.strip("#")
    return RGBColor(int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16))


def set_text(tf, paragraphs, size=13.4, color="#1F2937", bold_first=False):
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for i, txt in enumerate(paragraphs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(8)
        p.line_spacing = 1.08
        run = p.add_run()
        run.text = txt
        run.font.name = "Microsoft YaHei"
        run.font.size = Pt(size)
        run.font.color.rgb = rgb(color)
        run.font.bold = bool(bold_first and i == 0)


def add_title(slide, title, section, num, accent):
    box = slide.shapes.add_textbox(Inches(0.42), Inches(0.23), Inches(9.0), Inches(0.48))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.name = "Microsoft YaHei"
    run.font.size = Pt(23)
    run.font.bold = True
    run.font.color.rgb = rgb("#1F2937")
    tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.15), Inches(0.25), Inches(2.75), Inches(0.36))
    tag.fill.solid()
    tag.fill.fore_color.rgb = rgb(accent)
    tag.line.color.rgb = rgb(accent)
    tag.text_frame.text = f"{section}  ·  {num:02d}"
    tag.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    tag.text_frame.paragraphs[0].runs[0].font.name = "Microsoft YaHei"
    tag.text_frame.paragraphs[0].runs[0].font.size = Pt(10.5)
    tag.text_frame.paragraphs[0].runs[0].font.bold = True
    tag.text_frame.paragraphs[0].runs[0].font.color.rgb = rgb("#FFFFFF")


def add_image_panel(slide, img_path, caption=None):
    x, y, w, h = Inches(0.42), Inches(0.93), Inches(8.68), Inches(5.95)
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    panel.fill.solid()
    panel.fill.fore_color.rgb = rgb("#FFFFFF")
    panel.line.color.rgb = rgb("#D5E2DF")
    panel.line.width = Pt(1.2)
    im = Image.open(img_path)
    iw, ih = im.size
    max_w, max_h = Inches(8.38), Inches(5.48 if caption else 5.62)
    scale = min(max_w / iw, max_h / ih)
    pw, ph = int(iw * scale), int(ih * scale)
    px = x + int((w - pw) / 2)
    py = y + Inches(0.18) + int((max_h - ph) / 2)
    slide.shapes.add_picture(str(img_path), px, py, width=pw, height=ph)
    if caption:
        c = slide.shapes.add_textbox(x + Inches(0.22), y + h - Inches(0.34), w - Inches(0.44), Inches(0.22))
        ctf = c.text_frame
        ctf.text = caption
        ctf.paragraphs[0].runs[0].font.name = "Microsoft YaHei"
        ctf.paragraphs[0].runs[0].font.size = Pt(8.5)
        ctf.paragraphs[0].runs[0].font.color.rgb = rgb("#64748B")
        ctf.paragraphs[0].alignment = PP_ALIGN.CENTER


def add_script_panel(slide, heading, paras, accent):
    x, y, w, h = Inches(9.32), Inches(0.93), Inches(3.58), Inches(5.95)
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    panel.fill.solid()
    panel.fill.fore_color.rgb = rgb("#FFFFFF")
    panel.line.color.rgb = rgb("#D5E2DF")
    panel.line.width = Pt(1.2)
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(0.09), h)
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = rgb(accent)
    stripe.line.color.rgb = rgb(accent)
    head = slide.shapes.add_textbox(x + Inches(0.27), y + Inches(0.24), w - Inches(0.52), Inches(0.46))
    htf = head.text_frame
    htf.text = heading
    htf.paragraphs[0].runs[0].font.name = "Microsoft YaHei"
    htf.paragraphs[0].runs[0].font.bold = True
    htf.paragraphs[0].runs[0].font.size = Pt(14.5)
    htf.paragraphs[0].runs[0].font.color.rgb = rgb(accent)
    body = slide.shapes.add_textbox(x + Inches(0.27), y + Inches(0.82), w - Inches(0.55), h - Inches(1.10))
    set_text(body.text_frame, paras, size=12.4, color="#1F2937")


def add_footer(slide, footer="Synchronized Breathing in Anion-Derived Interphases | ACS Energy Letters 2025"):
    box = slide.shapes.add_textbox(Inches(0.45), Inches(7.08), Inches(12.45), Inches(0.2))
    tf = box.text_frame
    tf.text = footer
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run = p.runs[0]
    run.font.name = "Microsoft YaHei"
    run.font.size = Pt(7.8)
    run.font.color.rgb = rgb("#94A3B8")


def add_slide(prs, title, section, num, img, caption, heading, paras, accent):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb("#F7FAF9")
    add_title(slide, title, section, num, accent)
    add_image_panel(slide, img, caption)
    add_script_panel(slide, heading, paras, accent)
    add_footer(slide)


def add_cover(prs, img_path, logo_path):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb("#F7FAF9")
    add_image_panel(slide, img_path, "论文首页与核心图示")
    x, y, w, h = Inches(9.32), Inches(0.93), Inches(3.58), Inches(5.95)
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    panel.fill.solid()
    panel.fill.fore_color.rgb = rgb("#FFFFFF")
    panel.line.color.rgb = rgb("#D5E2DF")
    slide.shapes.add_picture(str(logo_path), x + Inches(0.15), y + Inches(0.18), width=Inches(0.72), height=Inches(0.72))
    uni = slide.shapes.add_textbox(x + Inches(0.98), y + Inches(0.23), Inches(2.8), Inches(0.55))
    uni.text_frame.text = "安徽大学\nANHUI UNIVERSITY"
    for p in uni.text_frame.paragraphs:
        for r in p.runs:
            r.font.name = "Microsoft YaHei"
            r.font.size = Pt(10.5)
            r.font.bold = True
            r.font.color.rgb = rgb("#0F766E")
    title = slide.shapes.add_textbox(x + Inches(0.25), y + Inches(1.15), w - Inches(0.5), Inches(1.25))
    tf = title.text_frame
    tf.text = "阴离子衍生界面中的\n同步“呼吸”行为"
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.name = "Microsoft YaHei"
            r.font.size = Pt(22)
            r.font.bold = True
            r.font.color.rgb = rgb("#1F2937")
    sub = slide.shapes.add_textbox(x + Inches(0.25), y + Inches(2.55), w - Inches(0.5), Inches(0.9))
    set_text(sub.text_frame, ["Synchronized Breathing in Anion-Derived Interphases", "ACS Energy Letters, 2025, 10, 3746-3754"], size=11.5, color="#475569")
    script = slide.shapes.add_textbox(x + Inches(0.25), y + Inches(3.55), w - Inches(0.5), Inches(1.6))
    set_text(
        script.text_frame,
        [
            "这次汇报围绕一个问题展开：锂金属电池中的界面，究竟是一层固定的保护膜，还是会随充放电可逆变化的动态反应层？",
            "论文用 Li||NMC811 全电池和两种模型电解液证明，F5DEE 诱导的阴离子衍生界面中，大量无定形无机物会驱动 SEI 与 CEI 同步“呼吸”。",
        ],
        size=11.8,
        color="#1F2937",
    )
    meta = slide.shapes.add_textbox(x + Inches(0.25), y + Inches(5.35), w - Inches(0.5), Inches(0.52))
    set_text(meta.text_frame, ["课程：电化学原理与方法    汇报人：陈治圩", "建议演讲节奏：10-12 min，约 1 min/页"], size=10.5, color="#64748B")
    add_footer(slide, "01 | 研究主题与汇报主线")


def main():
    base = find_base()
    img_root = base / "extracted_images"
    assets = base / "ppt_assets_v3"
    assets.mkdir(exist_ok=True)

    background = assets / "background_dynamic_interface.jpg"
    method = assets / "method_electrolytes.jpg"
    course = assets / "course_connection.jpg"
    summary = assets / "summary_integrated.jpg"
    save_background_diagram(background)
    save_method_diagram(method)
    save_course_diagram(course)
    save_summary_diagram(summary)

    board5 = assets / "board_slide5_evidence.jpg"
    make_board(
        [img_root / "slide5_img7_Picture 8.png", img_root / "slide5_img6_Picture 7.png"],
        ["Figure S2：XRD 精修显示晶态组分", "Figure S6：晶态比例并不能覆盖全部界面组成"],
        board5,
    )
    board8 = assets / "board_slide8_mechanism.jpg"
    make_board(
        [img_root / "slide8_img6_Picture 7.png", img_root / "slide8_img7_Picture 8.png"],
        ["Figure 4：SEI/CEI 同步呼吸机制", "Figure S30：不同电解液中的界面演化对比"],
        board8,
    )

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    add_cover(prs, img_root / "slide1_img7_Picture 8.png", img_root / "slide1_img1_Picture 2.png")

    slides = [
        {
            "title": "锂金属电池：为什么界面是核心问题？",
            "section": "研究背景",
            "num": 2,
            "img": background,
            "caption": "自绘示意：Li||NMC811 全电池中的 SEI、CEI 与界面串扰",
            "heading": "从静态膜到动态界面",
            "accent": "#2563EB",
            "paras": [
                "锂金属负极的理论容量很高，但真实循环中最先失控的往往不是体相电极，而是电解液分解形成的界面层。",
                "传统解释强调 LiF、Li₂O 等晶态无机物，认为它们越稳定越好；但这种视角容易把 SEI 和 CEI 看成循环后固定不变的一层膜。",
                "本文的问题更接近真实全电池：如果电极电位在充放电中不断变化，界面组分是否也会沉积、溶解和再分配？SEI 与 CEI 是否会同步变化？",
            ],
        },
        {
            "title": "实验设计：用模型电解液区分成膜来源",
            "section": "研究方法",
            "num": 3,
            "img": method,
            "caption": "自绘示意：DEE 与 F5DEE 对照，以及 XRD/WAXS、XAS、PDF、TEM/XPS 证据链",
            "heading": "同一平台，改变溶剂结构",
            "accent": "#0F766E",
            "paras": [
                "作者选择 1.2 M LiFSI in DEE 作为对照体系，再把溶剂氟化为 F5DEE。氟化会削弱溶剂化能力，使 FSI⁻ 更容易进入反应并主导成膜。",
                "这两个体系都在 Li||NMC811 全电池中测试，因此结果包含正极、负极和电解液之间的串扰，而不是只看 Li||Cu 半电池。",
                "表征上，XRD/WAXS 负责看晶态和宽峰，XAS 追踪 N、O、F、S 的局域电子结构，PDF、TEM 和 XPS 用来补充短程结构、厚度和价态信息。",
            ],
        },
        {
            "title": "晶态 LiF 之外：无定形无机物是阴离子衍生界面的主体",
            "section": "结果一",
            "num": 4,
            "img": img_root / "slide4_img6_Picture 7.png",
            "caption": "Figure 1：F5DEE 与 DEE 中 SEI 的 XRD/WAXS、N/O/F/S XAS 和结构示意",
            "heading": "图 1 先回答“界面由谁组成”",
            "accent": "#0F766E",
            "paras": [
                "左侧图中，F5DEE 的低角宽峰非常明显，说明界面中存在大量无长程有序结构的组分；这部分不能简单归因于晶态 LiF 或 Li₂O。",
                "N、O、F、S 边 XAS 进一步说明，这些组分来自 FSI⁻ 分解，包含含硫、含氧、含氮的无定形无机网络。",
                "因此，阴离子衍生界面并不是“更多 LiF”这么简单。它更像晶态 LiF/Li₂O 骨架与无定形无机物交织形成的复合层。",
            ],
        },
        {
            "title": "证据链补强：只看晶体峰会低估界面复杂性",
            "section": "结果一",
            "num": 5,
            "img": board5,
            "caption": "补充数据：晶态比例与 XRD 精修结果共同说明晶体不是全部界面",
            "heading": "XRD 给出边界，XAS/PDF 补上盲区",
            "accent": "#D97706",
            "paras": [
                "补充图显示，DEE 和 F5DEE 的晶态组分比例确实不同；但无论哪种体系，晶体都不能代表完整界面。",
                "如果只比较 LiF 峰强，就容易把“高 LiF 含量”当成阴离子衍生界面的全部解释，忽略那些没有长程有序、但含量很高的无定形物种。",
                "这也是本文方法上的价值：用多种表征把常规 XRD 看不清的局域结构拉出来，重新定义了阴离子衍生 SEI 的主体成分。",
            ],
        },
        {
            "title": "SEI 不是静态膜：充放电过程中发生可逆变化",
            "section": "结果二",
            "num": 6,
            "img": img_root / "slide6_img6_Picture 7.png",
            "caption": "Figure 2：不同循环次数与荷电状态下的 SEI XRD/WAXS 和 S XAS",
            "heading": "负极侧：充电增强，放电减弱",
            "accent": "#2563EB",
            "paras": [
                "图 2 对比了 30 圈和 100 圈后，充电态与放电态的 SEI。DEE 体系变化较小，而 F5DEE 体系的宽峰在充电态明显增强。",
                "S XAS 的变化说明，真正随状态改变的是 FSI⁻ 分解产生的含硫无定形物种，而不是单纯的 LiF 晶体增减。",
                "可以把负极侧理解为：充电时锂在负极沉积，低电位强还原环境促进阴离子分解和无定形物沉积；放电时部分组分溶回电解液，SEI 信号减弱。",
            ],
        },
        {
            "title": "CEI 也在同步变化，而且方向与 SEI 相反",
            "section": "结果三",
            "num": 7,
            "img": img_root / "slide7_img6_Picture 7.png",
            "caption": "Figure 3：F5DEE 中 CEI 的 O/S/F XAS、TEM 与 C XPS 证据",
            "heading": "正极侧：充电变薄，放电增厚",
            "accent": "#BE185D",
            "paras": [
                "图 3 把视角转到 NMC811 正极。O K-edge 中 TM-O 信号可以作为 CEI 厚度的间接指标：能看到体相信号，说明表面覆盖层更薄。",
                "TEM 直接给出厚度差异：充电态 CEI 约 1-1.5 nm，放电态可到 5-6 nm。S、F XAS 和 C XPS 也支持组成随状态变化。",
                "最关键的是方向相反：充电时 SEI 增强而 CEI 减弱；放电时 SEI 减弱而 CEI 增强。这说明两个界面不是孤立变化，而是在全电池中耦合。",
            ],
        },
        {
            "title": "同步呼吸机制：沉积与溶解的动态平衡",
            "section": "机理模型",
            "num": 8,
            "img": board8,
            "caption": "Figure 4 & Figure S30：阴离子衍生无定形组分在正负极间的可逆再分配",
            "heading": "“呼吸”的本质是可逆再分配",
            "accent": "#0F766E",
            "paras": [
                "论文把这种现象称为同步呼吸：界面厚度和组成随充放电状态可逆变化，背后是无定形阴离子分解产物的沉积与溶解竞争。",
                "充电时，负极还原性增强，FSI⁻ 更容易分解并沉积在 SEI 中；与此同时，正极侧部分无定形组分溶出，CEI 变薄。",
                "放电时过程反向，溶出的物种又更倾向在正极侧累积。因此，F5DEE 体系中的 SEI 和 CEI 像一对耦合界面，而不是两个彼此独立的保护层。",
            ],
        },
        {
            "title": "性能意义：动态平衡帮助延缓界面持续失控",
            "section": "性能验证",
            "num": 9,
            "img": img_root / "slide9_img6_Picture 7.png",
            "caption": "Figure S1：Li||NMC811 全电池在 DEE 与 F5DEE 电解液中的循环表现",
            "heading": "稳定性来自“可逆”，不只是“更多无机物”",
            "accent": "#D97706",
            "paras": [
                "性能图显示，F5DEE 体系在 Li||NMC811 全电池中容量保持更好，库伦效率也更稳定。",
                "这里的原因不能只说成 LiF 更多。更合理的解释是：阴离子衍生的复合界面既能形成保护作用，又能通过可逆呼吸释放一部分界面累积压力。",
                "当然，界面组分变化仍会消耗电子并影响效率；但相比持续不可逆增厚，可逆沉积/溶解让盐阴离子的消耗和阻抗增长更可控。",
            ],
        },
        {
            "title": "回到课本：界面、电位与电化学动力学",
            "section": "课程连接",
            "num": 10,
            "img": course,
            "caption": "自绘示意：热力学、动力学与表征方法如何共同解释动态界面",
            "heading": "把论文放回电化学框架",
            "accent": "#2563EB",
            "paras": [
                "从热力学看，不同电位下含硫、含氧无定形物种的稳定性不同，这决定它们更倾向沉积还是溶解。",
                "从动力学看，SEI 和 CEI 改变 Li⁺ 迁移路径、副反应速率和极化大小；界面变化越不可逆，循环中效率和阻抗越容易恶化。",
                "从表征方法看，XRD 只能看长程有序晶体，而真正影响界面行为的关键物种可能是无定形的，所以需要 XAS、PDF 等局域结构手段补充。",
            ],
        },
        {
            "title": "总结与启示",
            "section": "Take-home",
            "num": 11,
            "img": summary,
            "caption": "自绘总结图：背景、方法、核心发现与电解液设计启示",
            "heading": "最后带走三句话",
            "accent": "#0F766E",
            "paras": [
                "第一，阴离子衍生界面不是只有 LiF 晶体。F5DEE 诱导 FSI⁻ 分解，形成富含 N、O、S、F 的无定形无机网络，这是本文最重要的组成认识。",
                "第二，SEI 与 CEI 会随充放电发生方向相反、节奏同步的可逆变化：充电时 SEI 增强、CEI 减弱，放电时相反。",
                "第三，设计下一代电解液时，不能只追求“更硬、更无机”的界面，还要关注界面在真实工作状态下是否能可逆演化，并抑制持续副反应积累。",
            ],
        },
    ]

    for s in slides:
        add_slide(
            prs,
            s["title"],
            s["section"],
            s["num"],
            s["img"],
            s["caption"],
            s["heading"],
            s["paras"],
            s["accent"],
        )

    out = base / "report_v3_optimized.pptx"
    prs.save(out)
    print(out)


if __name__ == "__main__":
    main()
