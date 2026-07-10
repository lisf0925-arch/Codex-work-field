from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor


EMU = 914400


COLORS = {
    "bg": "FFFFFF",
    "primary": "1F4E79",
    "accent": "2E75B6",
    "body": "2D2D2D",
    "muted": "777777",
    "rule": "D9E2EC",
    "light": "F4F8FB",
    "highlight": "FFF2CC",
    "green": "0F766E",
    "rose": "B83280",
    "orange": "D97706",
}

FONT = "Microsoft YaHei"


def rgb(hex_color):
    hex_color = hex_color.strip("#")
    return RGBColor(int(hex_color[:2], 16), int(hex_color[2:4], 16), int(hex_color[4:], 16))


def find_base():
    matches = list(Path("D:/Program Files/Desktop").glob("*/report_v2.pptx"))
    if not matches:
        raise FileNotFoundError("Could not find report_v2.pptx under Desktop subfolders")
    return matches[0].parent


def set_run(run, size, color="body", bold=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.color.rgb = rgb(COLORS[color] if color in COLORS else color)
    run.font.bold = bold


def add_text(slide, text, x, y, w, h, size=18, color="body", bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.03)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = 1.05
    run = p.add_run()
    run.text = text
    set_run(run, size, color, bold)
    return box


def add_bullets(slide, bullets, x, y, w, h, size=15.5, color="body"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.space_after = Pt(8)
        p.line_spacing = 1.1
        for run in p.runs:
            set_run(run, size, color)
    return box


def add_title(slide, title, section, num):
    add_text(slide, title, 0.5, 0.22, 10.2, 0.62, 24, "primary", True)
    add_text(slide, f"{section} | {num:02d}", 11.25, 0.27, 1.55, 0.3, 10.5, "muted", False, PP_ALIGN.RIGHT)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.87), Inches(12.3), Inches(0.025))
    line.fill.solid()
    line.fill.fore_color.rgb = rgb(COLORS["rule"])
    line.line.color.rgb = rgb(COLORS["rule"])


def add_footer(slide, citation="Tan et al., ACS Energy Letters, 2025, 10, 3746-3754"):
    add_text(slide, citation, 0.5, 7.12, 8.0, 0.22, 9.5, "muted")
    add_text(slide, "学术汇报 | Synchronized Breathing in Anion-Derived Interphases", 8.2, 7.12, 4.6, 0.22, 9.5, "muted", False, PP_ALIGN.RIGHT)


def add_card(slide, x, y, w, h, title, body, accent="accent", fill="FFFFFF", title_size=15, body_size=12.5):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(COLORS[fill] if fill in COLORS else fill)
    shape.line.color.rgb = rgb(COLORS[accent] if accent in COLORS else accent)
    shape.line.width = Pt(1.2)
    add_text(slide, title, x + 0.12, y + 0.10, w - 0.24, min(0.28, max(0.18, h * 0.42)), title_size, accent, True)
    body_h = max(0.14, h - 0.52)
    add_text(slide, body, x + 0.12, y + min(0.45, max(0.30, h * 0.45)), w - 0.24, body_h, body_size, "body")
    return shape


def add_arrow(slide, x, y, w, h, color="accent", text=None, text_size=11):
    shape_type = MSO_SHAPE.RIGHT_ARROW
    if w < 0:
        x = x + w
        w = abs(w)
        shape_type = MSO_SHAPE.LEFT_ARROW
    if h < 0:
        y = y + h
        h = abs(h)
    arr = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    arr.fill.solid()
    arr.fill.fore_color.rgb = rgb(COLORS[color] if color in COLORS else color)
    arr.line.color.rgb = rgb(COLORS[color] if color in COLORS else color)
    if text:
        arr.text_frame.text = text
        arr.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        for run in arr.text_frame.paragraphs[0].runs:
            set_run(run, text_size, "FFFFFF", True)
    return arr


def add_left_panel(slide, title=None):
    panel = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.08), Inches(8.45), Inches(5.85))
    panel.fill.solid()
    panel.fill.fore_color.rgb = rgb("FFFFFF")
    panel.line.color.rgb = rgb(COLORS["rule"])
    panel.line.width = Pt(1)
    if title:
        add_text(slide, title, 0.75, 1.25, 7.95, 0.35, 16, "primary", True)
    return panel


def add_right_panel(slide, heading, bullets):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.25), Inches(1.08), Inches(3.55), Inches(5.85))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb("FFFFFF")
    shape.line.color.rgb = rgb(COLORS["rule"])
    shape.line.width = Pt(1)
    add_text(slide, heading, 9.48, 1.30, 3.1, 0.42, 16, "accent", True)
    add_bullets(slide, bullets, 9.48, 1.85, 3.08, 4.75, 15.2)


def fit_image(slide, path, x, y, w, h):
    from PIL import Image

    img = Image.open(path)
    iw, ih = img.size
    scale = min(w / iw, h / ih)
    pw = iw * scale
    ph = ih * scale
    px = x + (w - pw) / 2
    py = y + (h - ph) / 2
    return slide.shapes.add_picture(str(path), Inches(px), Inches(py), Inches(pw), Inches(ph))


def add_figure_slide(prs, num, section, title, image, fig_caption, heading, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, title, section, num)
    add_left_panel(slide)
    fit_image(slide, image, 0.72, 1.28, 7.98, 5.10)
    add_text(slide, fig_caption, 0.78, 6.45, 7.85, 0.28, 10.5, "muted", False, PP_ALIGN.CENTER)
    add_right_panel(slide, heading, bullets)
    add_footer(slide, f"Source: Tan et al. (2025), {fig_caption.split('：')[0]}")
    return slide


def cover(prs, img_root):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["primary"])
    fit_image(slide, img_root / "slide1_img7_Picture 8.png", 0.55, 0.72, 5.3, 3.1)
    add_text(slide, "阴离子衍生界面的关键不是静态保护，而是同步“呼吸”", 6.25, 0.85, 6.2, 1.4, 28, "FFFFFF", True)
    add_text(slide, "Synchronized Breathing in Anion-Derived Interphases", 6.25, 2.45, 5.9, 0.42, 16, "FFFFFF")
    add_text(slide, "ACS Energy Letters, 2025, 10, 3746-3754", 6.25, 2.92, 5.9, 0.36, 13, "FFFFFF")
    add_text(slide, "课程：电化学原理与方法\n汇报人：陈治圩    2026.07.04", 6.25, 4.15, 5.2, 0.8, 14, "FFFFFF")
    logo = img_root / "slide1_img1_Picture 2.png"
    slide.shapes.add_picture(str(logo), Inches(0.62), Inches(5.12), Inches(0.75), Inches(0.75))
    add_text(slide, "安徽大学  ANHUI UNIVERSITY", 1.52, 5.28, 4.0, 0.3, 13, "FFFFFF", True)
    add_text(slide, "主线：研究背景 → 方法对照 → SEI/CEI 证据 → 同步呼吸机制 → 电解液设计启示", 0.62, 6.62, 11.8, 0.36, 13, "FFFFFF")


def slide_context(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, "锂金属电池失效首先暴露在动态界面，而不是体相电极", "研究背景", 2)
    add_left_panel(slide, "Li||NMC811 全电池中的两个界面")

    # Editable battery schematic.
    add_card(slide, 0.95, 2.05, 1.55, 2.4, "Li 金属负极", "低电位\n强还原", "accent", "F4F8FB", 14, 13)
    add_card(slide, 6.75, 2.05, 1.55, 2.4, "NMC811 正极", "高电位\n易氧化", "green", "F4F8FB", 14, 13)
    ele = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.68), Inches(2.20), Inches(3.85), Inches(2.10))
    ele.fill.solid()
    ele.fill.fore_color.rgb = rgb("F8FAFC")
    ele.line.color.rgb = rgb(COLORS["rule"])
    add_text(slide, "电解液：1.2 M LiFSI", 3.28, 2.72, 2.7, 0.35, 17, "primary", True, PP_ALIGN.CENTER)
    add_text(slide, "Li⁺ 迁移 + 盐/溶剂分解", 3.25, 3.22, 2.75, 0.3, 13, "muted", False, PP_ALIGN.CENTER)
    add_card(slide, 2.40, 4.72, 1.55, 0.7, "SEI", "负极界面", "orange", "highlight", 14, 11)
    add_card(slide, 5.35, 4.72, 1.55, 0.7, "CEI", "正极界面", "rose", "FDF2F8", 14, 11)
    add_arrow(slide, 3.95, 3.05, 1.15, 0.28, "accent", "Li⁺", 10)
    add_arrow(slide, 5.08, 3.55, -1.15, 0.28, "green", None)

    add_card(slide, 0.95, 5.72, 2.25, 0.88, "传统解释", "稳定界面主要来自 LiF、Li₂O 等晶态无机物。", "primary", "FFFFFF", 13, 10.5)
    add_card(slide, 3.45, 5.72, 2.25, 0.88, "本文追问", "无定形无机物是否主导界面动态变化？", "accent", "FFFFFF", 13, 10.5)
    add_card(slide, 5.95, 5.72, 2.25, 0.88, "真实体系", "SEI 与 CEI 通过电解液串扰，不应孤立讨论。", "green", "FFFFFF", 13, 10.5)

    add_right_panel(slide, "开场要点", [
        "锂金属电池的瓶颈首先来自界面副反应。",
        "传统 LiF 叙事解释不了充放电过程中的可逆变化。",
        "本文把问题放回全电池：SEI 与 CEI 是否同步演化？",
    ])
    add_footer(slide)


def slide_methods(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, "DEE/F5DEE 对照把溶剂衍生与阴离子衍生成膜区分开", "研究方法", 3)
    add_left_panel(slide, "同一全电池平台，只改变溶剂结构")
    add_card(slide, 0.85, 1.95, 2.55, 1.75, "DEE 对照体系", "溶剂化能力较强；界面更偏溶剂衍生，晶态 LiH / LiF / Li₂O 信号更突出。", "accent", "FFFFFF", 15, 11.5)
    add_arrow(slide, 3.58, 2.55, 1.1, 0.42, "orange", "对照", 11)
    add_card(slide, 4.95, 1.95, 3.15, 1.75, "F5DEE 氟化体系", "氟化削弱溶剂化；FSI⁻ 更易进入成膜过程，形成 N/O/S/F 富集的无定形网络。", "green", "FFFFFF", 15, 11.5)

    add_text(slide, "证据链", 0.85, 4.15, 1.0, 0.32, 16, "primary", True)
    methods = [
        ("XRD / WAXS", "晶态峰 + 宽峰", "accent"),
        ("XAS", "N/O/F/S 局域结构", "green"),
        ("PDF", "短程有序", "orange"),
        ("TEM / XPS", "厚度与价态", "rose"),
    ]
    x = 0.85
    for name, body, color in methods:
        add_card(slide, x, 4.62, 1.72, 1.12, name, body, color, "F8FAFC", 12.5, 10.5)
        x += 1.88
    add_text(slide, "设计目的：让“晶态可见物”和“无定形关键物”分开被检验。", 0.9, 6.05, 7.4, 0.35, 13, "muted")

    add_right_panel(slide, "方法解读", [
        "两种电解液只改变溶剂氟化程度，便于比较成膜来源。",
        "全电池设计保留正负极串扰，比 Li||Cu 半电池更接近工作状态。",
        "XRD 看晶体，XAS/PDF 补足无定形与局域结构证据。",
    ])
    add_footer(slide)


def slide_dual_fig(prs, num, section, title, img1, label1, img2, label2, heading, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, title, section, num)
    add_left_panel(slide)
    fit_image(slide, img1, 0.85, 1.32, 7.75, 2.25)
    add_text(slide, label1, 0.85, 3.62, 7.75, 0.26, 10.5, "muted", False, PP_ALIGN.CENTER)
    fit_image(slide, img2, 0.85, 4.03, 7.75, 2.25)
    add_text(slide, label2, 0.85, 6.33, 7.75, 0.26, 10.5, "muted", False, PP_ALIGN.CENTER)
    add_right_panel(slide, heading, bullets)
    add_footer(slide, "Source: Tan et al. (2025), Supporting Information")


def slide_course(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, "电位、界面化学、传质与表征共同解释同步呼吸", "课程连接", 10)
    add_left_panel(slide, "第 10 页改为可编辑的“组成式整体”")

    # Four editable modules linked into one framework.
    add_card(slide, 0.85, 1.55, 2.35, 1.25, "1  电位驱动", "充电/放电改变正负极电位，进而改变界面物种稳定性。", "primary", "FFFFFF", 13.5, 10.7)
    add_card(slide, 6.15, 1.55, 2.35, 1.25, "2  界面化学", "FSI⁻ 分解产生 N/O/S/F 富集的无定形无机物。", "green", "FFFFFF", 13.5, 10.7)
    add_card(slide, 0.85, 5.00, 2.35, 1.25, "3  传质与串扰", "溶解物种通过电解液在 SEI 与 CEI 间再分配。", "orange", "FFFFFF", 13.5, 10.7)
    add_card(slide, 6.15, 5.00, 2.35, 1.25, "4  性能输出", "可逆变化减缓持续增厚，使阻抗与效率更可控。", "rose", "FFFFFF", 13.5, 10.7)

    center = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(3.45), Inches(2.95), Inches(2.50), Inches(1.45))
    center.fill.solid()
    center.fill.fore_color.rgb = rgb(COLORS["light"])
    center.line.color.rgb = rgb(COLORS["accent"])
    center.line.width = Pt(1.6)
    center.text_frame.text = "动态界面层\nSEI ↔ CEI"
    center.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    for p in center.text_frame.paragraphs:
        p.alignment = PP_ALIGN.CENTER
        for r in p.runs:
            set_run(r, 17, "primary", True)

    add_arrow(slide, 3.25, 2.05, 0.95, 0.22, "primary")
    add_arrow(slide, 5.35, 2.05, 0.95, 0.22, "green")
    add_arrow(slide, 3.25, 5.58, 0.95, 0.22, "orange")
    add_arrow(slide, 5.35, 5.58, 0.95, 0.22, "rose")

    # State-dependent strip.
    add_card(slide, 2.15, 4.42, 1.45, 0.62, "充电", "SEI↑ CEI↓", "accent", "F4F8FB", 11.5, 9.2)
    add_arrow(slide, 3.75, 4.55, 0.65, 0.18, "muted")
    add_card(slide, 4.55, 4.42, 1.45, 0.62, "放电", "SEI↓ CEI↑", "green", "F4F8FB", 11.5, 9.2)

    add_right_panel(slide, "讲述逻辑", [
        "这页把课程知识拆成四个可编辑模块。",
        "电位决定稳定性，界面化学决定物种来源。",
        "传质串扰把 SEI 与 CEI 连成一个系统。",
        "最后落到效率、阻抗和循环寿命。",
    ])
    add_footer(slide)


def slide_summary(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(COLORS["bg"])
    add_title(slide, "阴离子衍生界面的设计重点应从“更硬”转向“可逆响应”", "总结", 11)
    add_left_panel(slide, "Take-home messages")
    steps = [
        ("背景", "静态 LiF/Li₂O 叙事不足以解释全电池动态界面。", "primary"),
        ("方法", "DEE/F5DEE 对照 + XRD/WAXS/XAS/PDF/TEM/XPS 证据链。", "accent"),
        ("发现", "无定形阴离子分解产物驱动 SEI/CEI 同步呼吸。", "green"),
        ("启示", "电解液设计应关注可逆演化，而非只追求刚性无机层。", "orange"),
    ]
    y = 1.62
    for idx, (head, body, color) in enumerate(steps, 1):
        circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.92), Inches(y + 0.08), Inches(0.42), Inches(0.42))
        circ.fill.solid()
        circ.fill.fore_color.rgb = rgb(COLORS[color])
        circ.line.color.rgb = rgb(COLORS[color])
        circ.text_frame.text = str(idx)
        circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        for r in circ.text_frame.paragraphs[0].runs:
            set_run(r, 12, "FFFFFF", True)
        add_card(slide, 1.55, y, 6.75, 0.62, head, body, color, "FFFFFF", 13, 10.5)
        y += 1.13
    add_text(slide, "Q&A 时可停留在本页：核心贡献是把“阴离子衍生界面”从静态组成问题推进到工作状态下的动态演化问题。", 1.0, 6.35, 7.3, 0.38, 12.5, "muted")
    add_right_panel(slide, "最后三句话", [
        "F5DEE 让 FSI⁻ 主导成膜，产生大量无定形无机物。",
        "SEI 与 CEI 方向相反、节奏同步地可逆变化。",
        "好的界面不是完全不动，而是能响应电位并限制副反应累积。",
    ])
    add_footer(slide, "Full reference: Tan et al., Synchronized Breathing in Anion-Derived Interphases, ACS Energy Letters, 2025")


def main():
    base = find_base()
    img_root = base / "extracted_images"
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    cover(prs, img_root)
    slide_context(prs)
    slide_methods(prs)
    add_figure_slide(
        prs, 4, "结果一",
        "F5DEE 形成的 SEI 主体包含大量无定形阴离子分解产物",
        img_root / "slide4_img6_Picture 7.png",
        "Figure 1：SEI 的 XRD/WAXS、N/O/F/S XAS 与结构示意",
        "图 1 的结论",
        [
            "低角宽峰说明 F5DEE SEI 含大量无定形组分。",
            "N/O/F/S XAS 指向 FSI⁻ 分解产物。",
            "阴离子衍生界面不是简单的“更多 LiF”。",
        ],
    )
    slide_dual_fig(
        prs, 5, "结果一",
        "晶态比例不足以解释界面组成，必须引入局域结构证据",
        img_root / "slide5_img7_Picture 8.png",
        "Figure S2：XRD 精修结果",
        img_root / "slide5_img6_Picture 7.png",
        "Figure S6：晶态组分比例",
        "证据链补强",
        [
            "XRD 能识别晶体，却看不全无定形网络。",
            "晶态比例差异不能直接等同于界面质量。",
            "XAS/PDF 的局域信息是本文关键增量。",
        ],
    )
    add_figure_slide(
        prs, 6, "结果二",
        "F5DEE 中 SEI 在充电态增强、放电态减弱",
        img_root / "slide6_img6_Picture 7.png",
        "Figure 2：不同荷电状态下的 SEI XRD/WAXS 与 S XAS",
        "负极侧呼吸",
        [
            "充电态宽峰增强，说明无定形物种累积。",
            "S XAS 证明变化主体是含硫阴离子分解产物。",
            "放电后部分组分溶解，SEI 信号减弱。",
        ],
    )
    add_figure_slide(
        prs, 7, "结果三",
        "CEI 与 SEI 同步变化，但厚度方向相反",
        img_root / "slide7_img6_Picture 7.png",
        "Figure 3：CEI 的 O/S/F XAS、TEM 与 C XPS",
        "正极侧呼吸",
        [
            "O K-edge 中 TM-O 信号可指示 CEI 覆盖厚度。",
            "TEM 显示放电态 CEI 明显更厚。",
            "SEI 与 CEI 方向相反，说明二者被全电池耦合。",
        ],
    )
    slide_dual_fig(
        prs, 8, "机理模型",
        "同步呼吸来自无定形组分的沉积与溶解竞争",
        img_root / "slide8_img6_Picture 7.png",
        "Figure 4：SEI/CEI 同步呼吸机制",
        img_root / "slide8_img7_Picture 8.png",
        "Figure S30：不同电解液中界面演化对比",
        "机制归纳",
        [
            "充电：负极还原性增强，SEI 沉积占优。",
            "同时正极侧部分无定形组分溶出，CEI 变薄。",
            "放电反向进行，表现为同步但反向的呼吸。",
        ],
    )
    add_figure_slide(
        prs, 9, "性能验证",
        "可逆界面演化对应更稳定的 Li||NMC811 循环",
        img_root / "slide9_img6_Picture 7.png",
        "Figure S1：DEE 与 F5DEE 电解液中的全电池循环表现",
        "性能含义",
        [
            "F5DEE 体系容量衰减更慢。",
            "稳定性不只来自 LiF 增多。",
            "可逆界面演化让阻抗和副反应累积更可控。",
        ],
    )
    slide_course(prs)
    slide_summary(prs)

    out = base / "report_v4_editable.pptx"
    prs.save(out)
    print(out)


if __name__ == "__main__":
    main()
