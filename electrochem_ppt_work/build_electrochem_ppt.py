from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Cm, Pt


ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "pages"
ASSETS = ROOT / "generated_assets"
OUT = ROOT / "electrochem_TafIE_presentation.pptx"
TEMPLATE = ROOT / "template_molecular_photochemistry.pptx"

FONT = "Microsoft YaHei"
TITLE_FONT = "Microsoft YaHei UI"
BG = RGBColor(248, 250, 247)
INK = RGBColor(30, 38, 43)
MUTED = RGBColor(91, 104, 111)
TEAL = RGBColor(23, 132, 129)
GREEN = RGBColor(92, 145, 82)
AMBER = RGBColor(207, 143, 52)
CLAY = RGBColor(150, 84, 66)
PANEL = RGBColor(238, 244, 241)
LINE = RGBColor(205, 215, 211)


def clear_template_slides(prs: Presentation) -> None:
    slide_id_list = prs.slides._sldIdLst  # noqa: SLF001 - python-pptx has no public delete API.
    for slide_id in list(slide_id_list):
        rel_id = slide_id.rId
        prs.part.drop_rel(rel_id)
        slide_id_list.remove(slide_id)


def crop_page(name: str, box: tuple[int, int, int, int]) -> Path:
    ASSETS.mkdir(exist_ok=True)
    src = PAGES / name
    dst = ASSETS / f"{Path(name).stem}_{box[0]}_{box[1]}_{box[2]}_{box[3]}.png"
    if not dst.exists():
        Image.open(src).crop(box).save(dst)
    return dst


def set_background(slide, color=BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_text(slide, text, x, y, w, h, size=18, color=INK, bold=False, align=PP_ALIGN.LEFT,
             valign=MSO_ANCHOR.TOP, font=FONT, line_spacing=1.05):
    shape = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    frame = shape.text_frame
    frame.clear()
    frame.margin_left = Cm(0.05)
    frame.margin_right = Cm(0.05)
    frame.margin_top = Cm(0.03)
    frame.margin_bottom = Cm(0.03)
    frame.vertical_anchor = valign
    p = frame.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return shape


def add_title(slide, title, subtitle=None, section=None):
    if section:
        add_badge(slide, section, 1.15, 0.72, color=TEAL)
    add_text(slide, title, 1.1, 1.1, 18.2, 1.25, size=29, bold=True, font=TITLE_FONT)
    if subtitle:
        add_text(slide, subtitle, 1.15, 2.25, 17.7, 0.7, size=13, color=MUTED)


def add_footer(slide, idx):
    add_text(slide, "Isotope-dependent Tafel analysis | Electrocatalytic water splitting",
             1.1, 18.53, 14.0, 0.32, size=7.5, color=MUTED)
    add_text(slide, f"{idx:02d}", 32.0, 18.44, 1.0, 0.32, size=8.5, color=MUTED, align=PP_ALIGN.RIGHT)


def add_badge(slide, label, x, y, color=TEAL):
    shape = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, Cm(x), Cm(y), Cm(4.8), Cm(0.48))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(232, 245, 242)
    shape.line.color.rgb = color
    shape.line.width = Pt(0.7)
    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = FONT
    r.font.size = Pt(8)
    r.font.bold = True
    r.font.color.rgb = color
    return shape


def add_panel(slide, x, y, w, h, fill=PANEL, line=LINE):
    shape = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = line
    shape.line.width = Pt(0.6)
    return shape


def add_bullets(slide, items, x, y, w, h, size=16, color=INK, gap=0.75):
    for i, item in enumerate(items):
        yy = y + i * gap
        dot = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.OVAL, Cm(x), Cm(yy + 0.14), Cm(0.16), Cm(0.16))
        dot.fill.solid()
        dot.fill.fore_color.rgb = TEAL if i % 2 == 0 else AMBER
        dot.line.fill.background()
        add_text(slide, item, x + 0.38, yy, w - 0.4, 0.62, size=size, color=color)


def add_image_fit(slide, path, x, y, w, h, border=True):
    im = Image.open(path)
    iw, ih = im.size
    target = w / h
    ratio = iw / ih
    if ratio > target:
        pic_h = h
        pic_w = h * ratio
    else:
        pic_w = w
        pic_h = w / ratio
    pic_x = x + (w - pic_w) / 2
    pic_y = y + (h - pic_h) / 2
    shape = slide.shapes.add_picture(str(path), Cm(pic_x), Cm(pic_y), width=Cm(pic_w), height=Cm(pic_h))
    if border:
        frame = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h))
        frame.fill.background()
        frame.line.color.rgb = LINE
        frame.line.width = Pt(0.8)
    return shape


def add_metric(slide, value, label, x, y, color=TEAL):
    add_panel(slide, x, y, 5.3, 2.2, fill=RGBColor(255, 255, 255))
    add_text(slide, value, x + 0.35, y + 0.24, 4.55, 0.72, size=24, bold=True, color=color)
    add_text(slide, label, x + 0.38, y + 1.08, 4.5, 0.85, size=10.5, color=MUTED)


def blank_layout(prs):
    return prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[0]


def slide_blank(prs, idx, title=None, subtitle=None, section=None):
    slide = prs.slides.add_slide(blank_layout(prs))
    set_background(slide)
    if title:
        add_title(slide, title, subtitle, section)
    add_footer(slide, idx)
    return slide


def build():
    prs = Presentation(str(TEMPLATE)) if TEMPLATE.exists() else Presentation()
    if len(prs.slide_layouts) == 0:
        prs = Presentation()
    clear_template_slides(prs)
    prs.slide_width = Cm(33.867)
    prs.slide_height = Cm(19.05)

    # Crops focus on article figures while retaining enough caption/context to be interpretable.
    fig1 = crop_page("page_02.png", (20, 35, 930, 515))
    fig2 = crop_page("page_03.png", (20, 25, 930, 575))
    fig3 = crop_page("page_04.png", (25, 35, 925, 465))
    fig4 = crop_page("page_05.png", (20, 25, 930, 765))
    page_title = crop_page("page_01.png", (25, 70, 915, 470))
    page_conclusion = crop_page("page_06.png", (25, 560, 910, 1030))

    s = slide_blank(prs, 1)
    add_text(s, "同位素依赖 Tafel 分析", 1.2, 1.15, 17.2, 1.15, size=33, bold=True, font=TITLE_FONT)
    add_text(s, "探测电催化水分解中的质子转移动力学", 1.25, 2.45, 16.4, 0.72, size=18, color=TEAL, bold=True)
    add_text(s, "Nature Chemistry 论文汇报 | HER / OER | TafIE | RuO2 结构调控", 1.28, 3.25, 15.8, 0.55, size=12, color=MUTED)
    add_panel(s, 1.2, 4.45, 12.1, 7.1, fill=RGBColor(255, 255, 255))
    add_image_fit(s, page_title, 1.55, 4.75, 11.4, 6.45)
    add_panel(s, 15.0, 4.45, 16.9, 7.1, fill=RGBColor(237, 246, 241))
    add_text(s, "核心命题", 15.65, 5.0, 4.0, 0.55, size=16, bold=True, color=GREEN)
    add_text(s, "H/D 同位素替换引起的 Tafel 斜率变化，可作为判断速控步是否涉及协同质子-电子转移（CPET）的动力学探针。",
             15.65, 5.8, 14.8, 1.5, size=19, bold=True)
    add_bullets(s, ["避免传统 KIE 对“相同过电位”的严格依赖", "区分电化学 CPET 速控步与化学速控步", "揭示 pH 和局域结构对质子转移的影响"],
                15.7, 8.0, 14.5, 2.5, size=13.5)

    s = slide_blank(prs, 2, "汇报路线", "从方法问题出发，逐步落到催化剂结构设计启示", "Overview")
    steps = [
        ("01", "问题", "传统 H/D KIE 在电化学体系中难以直接比较"),
        ("02", "方法", "以 Tafel slope isotope effect（TafIE）观察动力学斜率变化"),
        ("03", "验证", "HER 中 TafIE 与 CPET 速控步相关"),
        ("04", "拓展", "OER 中 TafIE 呈现 pH 和催化剂结构依赖"),
        ("05", "案例", "m-RuO2 将酸性 OER 速控步从 CPET 转向化学步"),
        ("06", "意义", "为高效、稳定酸性 OER 催化剂设计提供机制依据"),
    ]
    for i, (num, head, body) in enumerate(steps):
        x = 1.35 + (i % 3) * 10.5
        y = 4.0 + (i // 3) * 5.2
        add_panel(s, x, y, 9.0, 3.8, fill=RGBColor(255, 255, 255))
        add_text(s, num, x + 0.35, y + 0.25, 1.4, 0.6, size=19, bold=True, color=AMBER)
        add_text(s, head, x + 1.75, y + 0.32, 5.9, 0.52, size=15, bold=True)
        add_text(s, body, x + 0.42, y + 1.22, 7.9, 1.55, size=13.2, color=MUTED)

    s = slide_blank(prs, 3, "为什么传统 KIE 在电催化中棘手", "关键难点不是“是否有同位素效应”，而是如何做公平比较", "Problem")
    add_metric(s, "KIE = rateH / rateD", "经典定义需要比较同一驱动力下的反应速率", 1.25, 4.1, color=CLAY)
    add_metric(s, "η 难精确对齐", "H/D 替换会改变热力学基准、iR 校正和界面状态", 7.15, 4.1, color=AMBER)
    add_metric(s, "J-E 非线性", "电位、电流、覆盖度和传质共同影响表观速率", 13.05, 4.1, color=TEAL)
    add_metric(s, "结论易混杂", "平衡同位素效应与潜在机制变化会干扰解释", 18.95, 4.1, color=GREEN)
    add_panel(s, 1.25, 8.0, 30.4, 5.1, fill=RGBColor(255, 255, 255))
    add_text(s, "作者的处理思路", 1.8, 8.55, 5.0, 0.55, size=16, bold=True, color=TEAL)
    add_text(s, "不直接比较同一过电位下的电流，而是在相同 log(J) 下比较 Tafel slope 是否随 H/D 替换发生系统性偏移。",
             1.8, 9.35, 27.8, 0.95, size=19, bold=True)
    add_text(s, "这样把注意力从“速率比”转向“动力学斜率变化”，更适合多步、界面状态复杂的电催化过程。",
             1.85, 10.65, 26.6, 0.75, size=14, color=MUTED)

    s = slide_blank(prs, 4, "TafIE 的判据", "Tafel 斜率是否因 H/D 替换发生偏移，反映速控步是否包含电荷转移中的质子参与", "Concept")
    add_panel(s, 1.15, 4.0, 13.9, 8.4, fill=RGBColor(255, 255, 255))
    add_text(s, "基本关系", 1.75, 4.55, 3.2, 0.55, size=16, bold=True, color=TEAL)
    add_text(s, "TS = dE / dlog(J) = 2.303RT / αF", 1.75, 5.35, 11.7, 0.75, size=20, bold=True)
    add_text(s, "α = n1 + n2β", 1.75, 6.45, 10.0, 0.65, size=20, bold=True, color=AMBER)
    add_bullets(s, ["若 RDS 是 CPET：n2 = 1，质子供体性质会影响 β、α 和 TS", "若 RDS 是化学步：n2 = 0，H/D 替换不应显著改变 TS"],
                1.85, 7.65, 11.8, 2.2, size=13.5)
    add_panel(s, 17.0, 4.0, 14.5, 8.4, fill=RGBColor(239, 247, 244))
    add_text(s, "读图逻辑", 17.6, 4.55, 3.6, 0.55, size=16, bold=True, color=GREEN)
    add_text(s, "H 电解液 TS vs D 电解液 TS", 17.6, 5.42, 10.5, 0.6, size=18, bold=True)
    add_bullets(s, ["数据偏离对角线：存在 TafIE，指向电化学 CPET 速控步", "数据落在对角线附近：无明显 TafIE，指向化学速控步或非 CPET 速控步", "重点在低电流区比较，以降低传质和气泡影响"],
                17.7, 6.65, 11.8, 2.7, size=13.2)

    s = slide_blank(prs, 5, "HER：用已知体系验证 TafIE", "Pt 催化 HER 中，TafIE 在中性/碱性更明显，符合水解离与 CPET 变慢的机制图像", "Result 1")
    add_image_fit(s, fig1, 1.15, 3.55, 16.6, 9.2)
    add_panel(s, 18.7, 3.55, 12.9, 9.2, fill=RGBColor(255, 255, 255))
    add_text(s, "读图重点", 19.25, 4.15, 4.2, 0.55, size=16, bold=True, color=TEAL)
    add_bullets(s, ["D 电解液中 HER 起始电位延迟，Tafel 斜率增大", "同一 log(J) 下比较 TS，可避免直接对齐 η 的困难", "酸性 Pt 上低电流区 TafIE 很弱：化学 Tafel 步可能为速控", "中性/碱性中 TafIE 更持久：水解离相关 CPET 更可能控制速率"],
                19.25, 5.15, 10.8, 4.3, size=13.2)
    add_text(s, "结论：TafIE 能把“同位素替换”转化为速控步性质的动力学判据。",
             19.25, 10.5, 10.7, 0.9, size=15.5, bold=True, color=GREEN)

    s = slide_blank(prs, 6, "OER：pH 改变质子转移特征", "RuO2 / IrO2 的 OER 结果显示，TafIE 在酸性和中性更明显，在碱性减弱或消失", "Result 2")
    add_image_fit(s, fig2, 1.15, 3.55, 16.8, 9.2)
    add_panel(s, 18.95, 3.55, 12.65, 9.2, fill=RGBColor(255, 255, 255))
    add_text(s, "机制解释", 19.5, 4.15, 4.2, 0.55, size=16, bold=True, color=TEAL)
    add_bullets(s, ["OER 涉及 4e-/4H+，中间体和 O-O 成键路径更复杂", "酸性/中性条件下，表面去质子化或亲核水攻击可进入 CPET 速控步", "碱性环境中 RuO2 和 IrO2 未观察到明显 TafIE，说明速控性质发生改变", "低电流区分析用于突出动力学变化、降低传质和气泡干扰"],
                19.5, 5.15, 10.6, 4.6, size=13.0)

    s = slide_blank(prs, 7, "酸性 OER：21 种催化剂的机制分类", "TafIE master plot 将催化剂分为 CPET 速控与化学步速控两类", "Result 3")
    add_image_fit(s, fig3, 1.15, 3.55, 16.9, 8.2)
    add_panel(s, 19.05, 3.55, 12.55, 8.2, fill=RGBColor(255, 255, 255))
    add_text(s, "分类规则", 19.6, 4.15, 4.2, 0.55, size=16, bold=True, color=TEAL)
    add_bullets(s, ["偏离对角线：H/D 替换改变 TS，RDS 倾向 CPET", "靠近对角线：无 TafIE，RDS 倾向化学步", "这种判据不依赖单一催化剂体系，可横向比较多种 OER 材料"],
                19.6, 5.1, 10.5, 3.1, size=13.5)
    add_text(s, "意义：把复杂的 OER 路径问题，压缩成一个可实验比较的“斜率指纹”。",
             19.6, 9.25, 10.4, 0.9, size=15.5, bold=True, color=GREEN)

    s = slide_blank(prs, 8, "结构依赖：RuO2 到 m-RuO2", "局域缺陷和晶格畸变让酸性 OER 从电化学 CPET 速控转向化学速控", "Case Study")
    add_image_fit(s, fig4, 1.0, 3.35, 18.2, 10.1)
    add_panel(s, 20.0, 3.35, 11.8, 10.1, fill=RGBColor(255, 255, 255))
    add_text(s, "关键观察", 20.55, 3.95, 4.0, 0.55, size=16, bold=True, color=TEAL)
    add_bullets(s, ["晶态 RuO2：酸性 OER 中存在 TafIE，指向 CPET RDS", "m-RuO2：缺陷和局域畸变增加，无明显 TafIE", "m-RuO2 在酸性 OER 中活性更高，稳定性也改善", "作者认为去耦合质子/电子转移有助于突破线性标度限制"],
                20.55, 4.95, 9.8, 4.4, size=13.0)
    add_text(s, "结构调控不只是“多缺陷”，而是改变了速控步的电化学/化学本质。",
             20.55, 10.65, 9.7, 1.0, size=15.2, bold=True, color=GREEN)

    s = slide_blank(prs, 9, "表征证据：表面物种演化与机制切换", "XAS、Raman、FT-IR 共同支持 m-RuO2 的局域键合和吸附物种变化", "Evidence")
    add_panel(s, 1.15, 3.55, 9.5, 8.4, fill=RGBColor(255, 255, 255))
    add_text(s, "XAS / EXAFS", 1.7, 4.1, 4.0, 0.55, size=16, bold=True, color=TEAL)
    add_bullets(s, ["m-RuO2 的 Ru 氧化态略低", "Ru-O 键长更短", "局域键合环境发生改变"],
                1.7, 5.05, 7.5, 2.4, size=13.4)
    add_panel(s, 12.15, 3.55, 9.5, 8.4, fill=RGBColor(255, 255, 255))
    add_text(s, "In situ Raman", 12.7, 4.1, 4.5, 0.55, size=16, bold=True, color=AMBER)
    add_bullets(s, ["RuO2 本体结构基本稳定", "m-RuO2 Raman 峰蓝移", "H/D 条件下表面应变响应不同"],
                12.7, 5.05, 7.5, 2.4, size=13.4)
    add_panel(s, 23.15, 3.55, 8.5, 8.4, fill=RGBColor(255, 255, 255))
    add_text(s, "In situ FT-IR", 23.7, 4.1, 4.3, 0.55, size=16, bold=True, color=GREEN)
    add_bullets(s, ["O-D 振动相对 O-H 红移", "氧化物/超氧物种随电位演化", "RuO2 与 m-RuO2 的 *O / *OOH 覆盖不同"],
                23.7, 5.05, 6.6, 2.7, size=13.1)
    add_text(s, "这些表征把 TafIE 的“斜率变化”连接到真实表面物种和局域结构变化。",
             2.0, 13.0, 27.8, 0.78, size=18, bold=True, color=INK)

    s = slide_blank(prs, 10, "机制图像：TafIE 如何指导催化剂设计", "从测斜率到判速控步，再到结构调控策略", "Synthesis")
    boxes = [
        ("H/D 替换", "改变质子供体与零点能相关项", TEAL),
        ("Tafel 斜率偏移", "观察 TS-H 与 TS-D 是否分离", AMBER),
        ("判断 RDS", "CPET：有 TafIE；化学步：无 TafIE", GREEN),
        ("结构设计", "调控缺陷、局域键长和表面质子化状态", CLAY),
        ("性能结果", "降低 OER 过电位，改善酸性稳定性", TEAL),
    ]
    for i, (head, body, color) in enumerate(boxes):
        x = 1.25 + i * 6.2
        add_panel(s, x, 5.05, 5.35, 4.25, fill=RGBColor(255, 255, 255))
        add_text(s, head, x + 0.35, 5.55, 4.4, 0.55, size=15.5, bold=True, color=color)
        add_text(s, body, x + 0.35, 6.55, 4.4, 1.35, size=12.4, color=MUTED)
        if i < len(boxes) - 1:
            add_text(s, "→", x + 5.45, 6.25, 0.7, 0.6, size=23, bold=True, color=LINE)
    add_panel(s, 3.0, 11.0, 27.8, 2.1, fill=RGBColor(239, 247, 244))
    add_text(s, "一句话总结", 3.55, 11.42, 4.2, 0.55, size=15, bold=True, color=TEAL)
    add_text(s, "TafIE 的价值在于：它把难以直接观察的界面质子转移动力学，转译成可比较的 Tafel 斜率响应。",
             7.55, 11.36, 21.8, 0.7, size=16.5, bold=True)

    s = slide_blank(prs, 11, "局限与可延展方向", "这篇工作的强点是方法普适性，下一步挑战是活性位点精确关联", "Discussion")
    add_panel(s, 1.2, 3.8, 14.8, 8.6, fill=RGBColor(255, 255, 255))
    add_text(s, "局限", 1.8, 4.35, 3.0, 0.55, size=16, bold=True, color=CLAY)
    add_bullets(s, ["粉末/多晶材料难以精确定位 TafIE 对应的活性晶面或位点", "高电流区可能混入传质、气泡、覆盖度和机制切换影响", "D2O/氘代电解液纯度需要严格控制"],
                1.85, 5.35, 12.4, 3.0, size=13.5)
    add_panel(s, 17.1, 3.8, 14.5, 8.6, fill=RGBColor(255, 255, 255))
    add_text(s, "展望", 17.7, 4.35, 3.0, 0.55, size=16, bold=True, color=GREEN)
    add_bullets(s, ["单晶电极：建立 TafIE 与明确结构位点的对应关系", "DFT 动力学：同时关联过电位、吸附热力学与反应速率", "拓展反应：CO2RR、NRR、ORR 等含质子转移的电催化过程"],
                17.75, 5.35, 12.0, 3.0, size=13.5)

    s = slide_blank(prs, 12, "Take-home Messages", "这篇文章最值得带走的三点", "Summary")
    add_panel(s, 1.35, 4.0, 30.1, 2.2, fill=RGBColor(255, 255, 255))
    add_text(s, "1", 2.0, 4.43, 0.7, 0.6, size=22, bold=True, color=TEAL)
    add_text(s, "TafIE 是一种更适合电催化界面的 H/D 同位素动力学分析方式。",
             3.0, 4.38, 25.8, 0.75, size=18, bold=True)
    add_panel(s, 1.35, 7.0, 30.1, 2.2, fill=RGBColor(255, 255, 255))
    add_text(s, "2", 2.0, 7.43, 0.7, 0.6, size=22, bold=True, color=AMBER)
    add_text(s, "Tafel 斜率是否发生 H/D 偏移，可用于区分 CPET 速控步和化学速控步。",
             3.0, 7.38, 26.0, 0.75, size=18, bold=True)
    add_panel(s, 1.35, 10.0, 30.1, 2.2, fill=RGBColor(255, 255, 255))
    add_text(s, "3", 2.0, 10.43, 0.7, 0.6, size=22, bold=True, color=GREEN)
    add_text(s, "m-RuO2 的局域结构调控使酸性 OER 机制转向化学步，并带来活性/稳定性提升。",
             3.0, 10.38, 26.0, 0.75, size=18, bold=True)
    add_text(s, "Reference: J. Huang et al., Nature Chemistry, 2025, DOI: 10.1038/s41557-025-01934-5",
             1.35, 14.25, 25.0, 0.4, size=9.5, color=MUTED)

    s = slide_blank(prs, 13, "附录：论文结论摘录", "用于核对原文论述", "Appendix")
    add_image_fit(s, page_conclusion, 3.0, 3.25, 27.5, 11.3)

    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
