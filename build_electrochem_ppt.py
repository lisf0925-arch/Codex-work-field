from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Cm, Pt


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

LOGO = ROOT / "work" / "template_media" / "image1.png"
CROPS = ROOT / "work" / "crops"


GREEN = RGBColor(0, 82, 73)
LIGHT_GREEN = RGBColor(226, 239, 235)
MID_GREEN = RGBColor(79, 132, 122)
ORANGE = RGBColor(214, 115, 47)
DARK = RGBColor(38, 48, 52)
GRAY = RGBColor(100, 112, 116)
PALE = RGBColor(247, 250, 249)
WHITE = RGBColor(255, 255, 255)


def add_textbox(slide, x, y, w, h, text="", font_size=18, bold=False, color=DARK,
                font="Microsoft YaHei", fill=None, line=None, margin=0.12):
    shape = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Cm(margin)
    tf.margin_right = Cm(margin)
    tf.margin_top = Cm(margin)
    tf.margin_bottom = Cm(margin)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = color
    if fill is not None:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line is not None:
        shape.line.color.rgb = line
        shape.line.width = Pt(0.75)
    else:
        shape.line.fill.background()
    return shape


def add_rich_paragraphs(shape, paragraphs, font_size=13, color=DARK, bullet=False):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for i, text in enumerate(paragraphs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(5)
        p.line_spacing = 1.12
        if bullet:
            p.level = 0
            p._p.get_or_add_pPr().set("marL", "220000")
            p._p.get_or_add_pPr().set("indent", "-120000")


def add_header(slide, title, section, page_no):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    slide.shapes.add_shape(1, Cm(0), Cm(0), Cm(33.87), Cm(0.22)).fill.solid()
    slide.shapes[-1].fill.fore_color.rgb = GREEN
    add_textbox(slide, 1.0, 0.42, 23.2, 0.9, title, 21, True, GREEN)
    add_textbox(slide, 25.0, 0.52, 5.3, 0.55, section, 9.5, False, MID_GREEN)
    slide.shapes.add_picture(str(LOGO), Cm(31.1), Cm(0.35), Cm(1.15), Cm(1.15))
    line = slide.shapes.add_shape(1, Cm(1.0), Cm(1.55), Cm(30.9), Cm(0.025))
    line.fill.solid()
    line.fill.fore_color.rgb = LIGHT_GREEN
    line.line.fill.background()
    add_textbox(slide, 31.1, 18.35, 1.2, 0.35, f"{page_no:02d}", 8, False, GRAY)


def add_sidebar(slide, points, title="讲述要点"):
    box = slide.shapes.add_shape(1, Cm(23.35), Cm(2.05), Cm(9.15), Cm(15.55))
    box.fill.solid()
    box.fill.fore_color.rgb = PALE
    box.line.color.rgb = LIGHT_GREEN
    box.line.width = Pt(0.75)
    add_textbox(slide, 23.75, 2.35, 8.25, 0.65, title, 14, True, GREEN, fill=None)
    body = add_textbox(slide, 23.75, 3.15, 8.2, 13.9, "", 12, False, DARK)
    add_rich_paragraphs(body, points, font_size=12.2)


def add_img(slide, path, x, y, w=None, h=None):
    return slide.shapes.add_picture(str(path), Cm(x), Cm(y), width=Cm(w) if w else None, height=Cm(h) if h else None)


def add_caption(slide, x, y, w, text):
    add_textbox(slide, x, y, w, 0.65, text, 8.8, False, GRAY)


def add_badge(slide, x, y, text, color=GREEN):
    shp = slide.shapes.add_shape(5, Cm(x), Cm(y), Cm(3.2), Cm(0.82))
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()
    tf = shp.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = "Microsoft YaHei"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = WHITE


def build():
    prs = Presentation()
    prs.slide_width = Cm(33.87)
    prs.slide_height = Cm(19.05)
    blank = prs.slide_layouts[6]

    slides = []
    for _ in range(11):
        slides.append(prs.slides.add_slide(blank))

    # 1. Cover
    s = slides[0]
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = WHITE
    s.shapes.add_shape(1, Cm(0), Cm(0), Cm(33.87), Cm(0.35)).fill.solid()
    s.shapes[-1].fill.fore_color.rgb = GREEN
    s.shapes.add_picture(str(LOGO), Cm(1.3), Cm(0.95), Cm(1.7), Cm(1.7))
    add_textbox(s, 3.2, 1.0, 6.5, 0.65, "安徽大学", 18, True, GREEN)
    add_textbox(s, 3.2, 1.68, 7.0, 0.4, "ANHUI UNIVERSITY", 8.5, False, GRAY)
    add_textbox(s, 1.3, 4.1, 20.5, 2.3, "Synchronized Breathing in\nAnion-Derived Interphases", 31, True, DARK)
    add_textbox(s, 1.35, 6.75, 18.5, 0.8, "阴离子衍生界面中的同步“呼吸”行为", 19, True, GREEN)
    add_textbox(s, 1.38, 8.05, 18.2, 1.7,
                "课程：电化学原理与方法\n汇报人：陈治圩    汇报时间：2026.07.03", 13, False, DARK)
    add_img(s, CROPS / "paper_p01_title_toc.png", 19.55, 3.45, w=12.4)
    add_caption(s, 19.9, 11.75, 12.0, "文献来源：ACS Energy Letters, 2025, 10, 3746-3754")
    add_sidebar(s, [
        "本次汇报围绕锂金属电池中的电极/电解液界面展开，重点不是单纯介绍某一种电解液，而是说明界面在充放电过程中会发生可逆的组成和厚度变化。",
        "作者把这种变化称为 synchronized breathing，也就是 SEI 和 CEI 的同步呼吸。这里的 SEI 是负极界面，CEI 是正极界面，两者不是孤立形成的，而会在全电池中发生耦合。",
        "这篇文章对电化学课程很典型：它把电解液溶剂化结构、界面反应、充放电电位变化和表征方法联系起来，有助于理解真实电池中界面并非静态保护膜。"
    ])

    # 2. Background
    s = slides[1]
    add_header(s, "研究背景：锂金属电池为什么关注界面？", "背景与问题", 2)
    add_badge(s, 1.25, 2.35, "Li 金属负极")
    add_badge(s, 7.2, 2.35, "NMC811 正极", ORANGE)
    add_badge(s, 13.25, 2.35, "电解液分解")
    add_badge(s, 19.25, 2.35, "SEI / CEI")
    for x1, x2 in [(4.55, 6.95), (10.5, 13.0), (16.6, 19.0)]:
        line = s.shapes.add_shape(1, Cm(x1), Cm(2.72), Cm(x2-x1), Cm(0.06))
        line.fill.solid()
        line.fill.fore_color.rgb = LIGHT_GREEN
        line.line.fill.background()
    add_textbox(s, 1.35, 4.0, 20.5, 2.3,
                "锂金属电池具有很高的理论容量，但锂负极表面极易与电解液反应形成 SEI；高镍 NMC 正极在高电压下也会形成 CEI。界面既决定离子传输和电子阻隔，也决定副反应速率、阻抗增长和循环寿命。", 18, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 1.35, 7.0, 9.7, 4.0,
                "传统认识\n• LiF、Li2O 等晶态无机物常被认为是稳定界面的核心。\n• 许多研究主要看 Li||Cu 半电池，忽略正负极串扰。", 16, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 12.1, 7.0, 9.7, 4.0,
                "本文问题\n• 无定形无机物是否也大量存在？\n• SEI 与 CEI 是否会随充放电同步变化？\n• 阴离子衍生界面的动态行为如何影响性能？", 16, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 1.35, 12.0, 20.45, 3.3,
                "论文的关键切入点是：界面不是一次形成后保持不变的固体层，而是在电极电位、离子浓度和分解/溶解平衡共同作用下持续演化。理解这种动态过程，比只比较循环后某一时刻的成分更接近真实电化学体系。", 17, False, GREEN, fill=LIGHT_GREEN, line=LIGHT_GREEN)
    add_sidebar(s, [
        "锂金属负极的优势是容量高，但它的表面化学非常活泼，所以电解液会还原分解并形成 SEI。SEI 需要允许 Li+ 通过，同时阻止电子继续穿透，否则副反应会不断发生。",
        "在全电池中，正极一侧也有 CEI。特别是 NMC811 这类高镍正极在高电压下表面反应强烈，因此正负极界面之间可能存在串扰。",
        "这篇文章想回答一个更动态的问题：阴离子衍生界面在充放电过程中到底是变厚、变薄，还是组成发生可逆重排？这正是电化学界面动力学的问题。"
    ])

    # 3. Experimental design
    s = slides[2]
    add_header(s, "实验设计：用模型电解液区分溶剂衍生与阴离子衍生界面", "体系与方法", 3)
    add_textbox(s, 1.15, 2.2, 10.1, 2.5,
                "DEE 电解液\n1.2 M LiFSI in DEE\n溶剂化能力较强，界面更偏溶剂衍生。", 17, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 12.0, 2.2, 10.1, 2.5,
                "F5DEE 电解液\n1.2 M LiFSI in F5DEE\n氟化削弱溶剂化能力，促进 FSI− 阴离子参与成膜。", 17, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 1.15, 5.55, 20.95, 2.0,
                "电池结构：Li || NMC811 全电池；循环条件：0.1 C 活化后 0.3 C，在 2.8-4.4 V 区间循环。", 18, True, GREEN)
    add_textbox(s, 1.15, 8.0, 6.2, 4.3, "XRD / WAXS\n识别晶态物种与低角无定形峰", 18, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 8.45, 8.0, 6.2, 4.3, "XAS\n看 N、O、F、S 的局域电子结构", 18, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 15.75, 8.0, 6.2, 4.3, "PDF / TEM / XPS\n补充短程结构、形貌和表面价态", 18, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 1.15, 13.05, 20.95, 2.8,
                "方法上的亮点是多尺度表征：XRD 看到长程有序晶体，XAS 对无定形物种更敏感，PDF 能补充短程结构信息。多种技术组合后，才有可能把“看不见的无定形界面”从常规 LiF 叙事中分离出来。", 16, False, DARK, fill=LIGHT_GREEN, line=LIGHT_GREEN)
    add_sidebar(s, [
        "作者选了两个模型电解液。DEE 可以作为对照，而 F5DEE 是氟化醚。氟化以后溶剂对 Li+ 的溶剂化能力变弱，FSI− 阴离子更容易进入第一溶剂化鞘并优先分解。",
        "这里使用 Li||NMC811 全电池，而不是简单的 Li||Cu 半电池，是为了把正极 CEI 和负极 SEI 同时纳入研究。",
        "表征手段也很关键：XRD 只能清楚识别晶体，XAS 和 PDF 则能帮助判断无定形的氮、氧、氟、硫物种。因此本文的证据链不是单一谱图，而是多技术交叉验证。"
    ])

    # 4. Figure 1
    s = slides[3]
    add_header(s, "Figure 1：F5DEE 形成更典型的阴离子衍生 SEI", "结果 1", 4)
    add_img(s, CROPS / "paper_fig1.png", 1.0, 2.15, w=21.4)
    add_caption(s, 1.1, 15.7, 20.6, "Figure 1：XRD、N/O/F/S XAS 与结构示意图比较 F5DEE 和 DEE 的 SEI 组成。")
    add_sidebar(s, [
        "这一页先比较两种电解液形成的 SEI。XRD 图中可以看到 LiF、Li2O、LiH 等晶态峰，但作者强调，晶态物种并不能解释全部界面组成。",
        "XAS 的 N、O、F、S 边进一步说明，F5DEE 的 SEI 中有大量由 FSI− 分解产生的含硫、含氧、含氮无定形无机物。也就是说，阴离子不只是贡献 LiF，而是形成了更复杂的无定形网络。",
        "右侧示意图给出直观结论：DEE 更偏溶剂衍生界面，而 F5DEE 更富含阴离子衍生的无定形组分。这为后面讨论“呼吸”行为埋下基础。"
    ])

    # 5. Amorphous evidence
    s = slides[4]
    add_header(s, "无定形无机物：被常规晶体峰掩盖的关键组分", "结果 2", 5)
    add_img(s, CROPS / "si_composition.png", 1.0, 2.25, w=9.3)
    add_img(s, CROPS / "si_figS3.png", 11.0, 2.25, w=11.2)
    add_caption(s, 1.05, 9.35, 21.0, "补充图：晶态组分比例和 XRD 精修结果显示，LiF 等晶态产物只是界面的一部分。")
    add_textbox(s, 1.05, 10.45, 21.1, 4.8,
                "如果只看 LiF 峰强，很容易把“高 LiF 含量”当成阴离子衍生界面的全部解释。但本文指出，XRD 能看到的是长程有序晶体；大量短程有序或无序的含硫/含氧/含氮物种需要借助 XAS、PDF 等方法识别。F5DEE 的优势并不只是生成更多 LiF，而是形成了包含晶态与无定形组分的复合界面。", 17, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_sidebar(s, [
        "这一页用补充数据强化 Figure 1 的结论。柱状图显示，DEE 和 F5DEE 中晶态成分比例不同，但无论哪种体系，晶态物种都不是界面的全部。",
        "从电化学角度看，界面的离子电导、电子绝缘性和机械稳定性不仅由 LiF 决定，也会受到无定形硫氧氮网络的影响。",
        "所以这篇文章的一个重要贡献是把研究视角从“有没有 LiF”推进到“晶态和无定形无机物如何共同演化”。这能解释为什么相似的晶态峰不一定对应相同的循环稳定性。"
    ])

    # 6. Figure 2
    s = slides[5]
    add_header(s, "Figure 2：SEI 在充放电中发生可逆“呼吸”", "结果 3", 6)
    add_img(s, CROPS / "paper_fig2.png", 1.0, 2.2, w=21.2)
    add_caption(s, 1.1, 15.6, 20.8, "Figure 2：不同循环次数、不同荷电状态下的 SEI XRD 与 S XAS。")
    add_sidebar(s, [
        "这一页是全文的第一个动态证据。作者在充电态和放电态分别取样，比较 30 圈和 100 圈后的 SEI。",
        "在 F5DEE 中，SEI 的信号在充电时增强、放电时减弱，说明 SEI 不是静态沉积层，而是会随电极状态发生可逆变化。",
        "S XAS 的变化尤其重要，因为它指向 FSI− 分解形成的含硫无定形物种。也就是说，呼吸行为主要来自无定形阴离子衍生产物的沉积和溶解，而不是简单的晶体 LiF 增减。"
    ])

    # 7. Figure 3
    s = slides[6]
    add_header(s, "Figure 3：CEI 也在呼吸，而且方向与 SEI 相反", "结果 4", 7)
    add_img(s, CROPS / "paper_fig3.png", 1.0, 2.0, w=21.2)
    add_caption(s, 1.1, 15.8, 20.8, "Figure 3：F5DEE 体系中 CEI 的 XAS、TEM、XPS 和 O K-edge 分析。")
    add_sidebar(s, [
        "这一页把视角从负极 SEI 转到正极 CEI。结果显示，F5DEE 的 CEI 同样具有动态变化，但变化方向与 SEI 相反。",
        "充电时，NMC 正极处于高电位，CEI 中部分无定形组分发生溶解或转化；放电时，这些组分又重新沉积或增强。因此 CEI 在放电态更厚或信号更强。",
        "这说明全电池中的两个界面是耦合的：同一批无定形无机组分可能在正负极之间经历沉积、溶解和再分配，这就是同步呼吸的实验基础。"
    ])

    # 8. Mechanism
    s = slides[7]
    add_header(s, "同步呼吸机理：沉积与溶解的竞争", "机理模型", 8)
    add_img(s, CROPS / "paper_fig4.png", 1.0, 2.0, w=20.9)
    add_img(s, CROPS / "si_scheme.png", 2.0, 9.35, w=18.9)
    add_caption(s, 1.1, 15.95, 20.8, "Figure 4 与 Figure S30：SEI/CEI 在充放电过程中的厚度和组成同步变化示意。")
    add_sidebar(s, [
        "作者把现象概括为同步呼吸：充电时，Li 从正极脱出并在负极沉积，负极侧 SEI 增长；同时正极侧 CEI 变薄。放电时，过程反过来，SEI 减弱而 CEI 增强。",
        "从电化学原理看，这可以理解为不同电位下无定形无机物的稳定性不同。沉积和溶解不是单向副反应，而是在充放电驱动力下达到新的动态平衡。",
        "这页图的价值在于把大量谱图归纳成一个可解释模型：F5DEE 诱导的阴离子衍生界面具有可逆调节能力，因此它不是僵硬的保护层，而是可响应电化学状态的界面体系。"
    ])

    # 9. Performance
    s = slides[8]
    add_header(s, "补充性能：界面呼吸与循环稳定性的联系", "性能验证", 9)
    add_img(s, CROPS / "si_figS1S2.png", 1.05, 2.15, w=13.0)
    add_img(s, CROPS / "paper_p01_title_toc.png", 1.05, 9.0, w=13.0)
    add_textbox(s, 15.0, 2.25, 7.1, 5.2,
                "F5DEE 体系在 Li||NMC811 全电池中表现出更稳定的容量保持和库伦效率。其根源不是单一 LiF 增多，而是阴离子衍生的复合界面能够缓冲循环中的界面变化。", 17, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 15.0, 8.3, 7.1, 5.6,
                "从课程角度理解，稳定循环意味着副反应电流更低、界面阻抗增长更可控、Li+ 跨界面传输更连续。界面“呼吸”如果是可逆和同步的，就可能降低不可逆失活。", 17, False, DARK, fill=LIGHT_GREEN, line=LIGHT_GREEN)
    add_sidebar(s, [
        "补充图给出了电化学性能证据。相比 DEE，F5DEE 体系容量衰减更慢，库伦效率更稳定，说明这种电解液确实改善了全电池循环。",
        "需要注意，性能提升不能简单归因于某一个峰或某一种物质。本文的解释是：F5DEE 促进阴离子衍生界面形成，而其中无定形无机组分提供了动态可逆的调节空间。",
        "换句话说，好的界面不一定是完全不变的界面，而可能是在电化学循环中能够可逆响应、同时避免持续副反应积累的界面。"
    ])

    # 10. Course connection
    s = slides[9]
    add_header(s, "与电化学原理的联系：界面、电位与动力学", "课程连接", 10)
    add_textbox(s, 1.15, 2.25, 6.6, 4.4, "界面热力学\n不同电位下，含硫/含氧无定形物种的稳定性不同，决定其沉积或溶解倾向。", 17, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 8.55, 2.25, 6.6, 4.4, "界面动力学\nSEI/CEI 改变 Li+ 迁移路径和副反应速率，进而影响极化和循环效率。", 17, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 15.95, 2.25, 6.6, 4.4, "表征方法\nXRD 看晶态长程有序，XAS/PDF 补充局域结构，适合研究无定形界面。", 17, False, DARK, fill=WHITE, line=LIGHT_GREEN)
    add_textbox(s, 1.15, 7.7, 21.4, 2.1,
                "电化学反应并不只发生在理想电极表面，而是发生在不断演化的界面层中。界面层的组成、厚度、离子电导和电子绝缘性共同决定电极反应是否可逆。", 19, True, GREEN, fill=LIGHT_GREEN, line=LIGHT_GREEN)
    add_textbox(s, 1.15, 10.65, 10.3, 4.65,
                "对 SEI：目标是抑制电子穿透和电解液持续还原，同时保持 Li+ 传输。F5DEE 中 SEI 的可逆增强说明负极低电位环境会促进阴离子衍生无定形物种沉积。", 16, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 12.2, 10.65, 10.3, 4.65,
                "对 CEI：目标是抵抗高电压氧化和过渡金属溶出。CEI 与 SEI 的相反变化提示，全电池中正负极界面之间存在物质和电荷耦合。", 16, False, DARK, fill=PALE, line=LIGHT_GREEN)
    add_sidebar(s, [
        "这一页可以把论文拉回课程主题。电化学原理强调电极电位、界面结构和反应动力学之间的关系，而这篇文章正好提供了一个真实例子。",
        "SEI 和 CEI 不只是材料表征对象，它们会改变电荷转移、电解液分解、电极极化和循环效率。界面越稳定，并不意味着完全不变化，而是不可逆副反应更少。",
        "多种同步辐射表征也提醒我们：电化学体系里很多关键物种是无定形或短程有序的，只用常规 XRD 很容易低估它们的作用。"
    ])

    # 11. Summary
    s = slides[10]
    add_header(s, "总结", "Take-home Messages", 11)
    add_textbox(s, 1.25, 2.3, 21.3, 2.4,
                "1. F5DEE 通过削弱溶剂化作用，促进 FSI− 阴离子参与界面形成，产生富含无定形无机物的 SEI/CEI。", 20, True, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 1.25, 5.4, 21.3, 2.4,
                "2. SEI 与 CEI 在充放电过程中呈现方向相反、节奏同步的“呼吸”：充电时 SEI 增强、CEI 减弱；放电时相反。", 20, True, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 1.25, 8.5, 21.3, 2.4,
                "3. 无定形阴离子衍生物种的沉积/溶解竞争，是解释界面动态行为和电池稳定性的关键。", 20, True, DARK, fill=PALE, line=LIGHT_GREEN)
    add_textbox(s, 1.25, 12.0, 21.3, 2.3,
                "启示：设计电解液时，除了追求高 LiF 或高无机含量，还应关注界面在实际充放电中的可逆演化能力。", 19, True, GREEN, fill=LIGHT_GREEN, line=LIGHT_GREEN)
    add_textbox(s, 7.2, 15.25, 10.0, 1.1, "谢谢！", 30, True, GREEN)
    add_sidebar(s, [
        "最后总结三点。第一，F5DEE 的氟化结构改变了溶剂化环境，使 FSI− 更容易分解并形成阴离子衍生界面。",
        "第二，本文最重要的发现是 SEI 和 CEI 的同步呼吸，这说明全电池中的两个界面具有耦合关系，而不是独立静态存在。",
        "第三，无定形无机物是理解这一现象的核心。未来设计电解液时，不能只看循环后 LiF 多不多，还要看界面能否在工作状态下保持可逆和稳定。"
    ], title="结束语")

    prs.save(OUT / "电化学原理与方法_阴离子衍生界面同步呼吸汇报.pptx")


if __name__ == "__main__":
    build()
