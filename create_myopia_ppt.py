"""
创建关于近视眼形成的PPT
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor


def set_slide_background_color(slide, r, g, b):
    """设置幻灯片背景颜色"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(r, g, b)


# 创建演示文稿
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# ========== 第1页：标题页 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加渐变背景效果
left = Inches(0)
top = Inches(0)
width = Inches(10)
height = Inches(7.5)
shape = slide.shapes.add_shape(1, left, top, width, height)  # Rectangle
fill = shape.fill
fill.solid()
fill.fore_color.rgb = RGBColor(70, 130, 180)  # SteelBlue

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
title_frame = title_box.text_frame
title_frame.text = "近视眼的形成"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(54)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(255, 255, 255)
title_para.alignment = PP_ALIGN.CENTER

# 添加副标题
subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(0.8))
subtitle_frame = subtitle_box.text_frame
subtitle_frame.text = "了解近视的成因与预防"
subtitle_para = subtitle_frame.paragraphs[0]
subtitle_para.font.size = Pt(28)
subtitle_para.font.color.rgb = RGBColor(240, 248, 255)
subtitle_para.alignment = PP_ALIGN.CENTER

# ========== 第2页：什么是近视眼 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
title_frame = title_box.text_frame
title_frame.text = "什么是近视眼？"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(40)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(70, 130, 180)

# 添加内容
content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4), Inches(5))
content_frame = content_box.text_frame
content_frame.word_wrap = True

points = [
    "• 近视眼是指眼球轴长过长，或晶状体折光能力过强",
    "• 远处物体的像落在视网膜前方，而非视网膜上",
    "• 看近处物体清晰，看远处物体模糊",
    "• 全球约有14亿近视人群",
    "• 中国青少年近视率超过50%"
]

for i, point in enumerate(points):
    if i == 0:
        p = content_frame.paragraphs[0]
    else:
        p = content_frame.add_paragraph()
    p.text = point
    p.font.size = Pt(22)
    p.font.color.rgb = RGBColor(50, 50, 50)
    p.space_after = Pt(12)

# 添加图片占位
img_box = slide.shapes.add_textbox(Inches(5), Inches(2), Inches(4.5), Inches(4))
img_frame = img_box.text_frame
img_frame.text = "近视眼成像原理图\n\n此处可插入图示\n显示正常与近视眼\n的光线聚焦差异"
img_para = img_frame.paragraphs[0]
img_para.font.size = Pt(18)
img_para.alignment = PP_ALIGN.CENTER

# ========== 第3页：近视眼的形成原因 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
title_frame = title_box.text_frame
title_frame.text = "近视眼的形成原因"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(40)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(70, 130, 180)

# 左侧内容
left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4.3), Inches(5))
left_frame = left_box.text_frame
left_frame.word_wrap = True

left_title = left_frame.paragraphs[0]
left_title.text = "遗传因素"
left_title.font.size = Pt(28)
left_title.font.bold = True
left_title.font.color.rgb = RGBColor(178, 34, 34)
left_title.space_after = Pt(16)

left_points = [
    "• 父母双方均为近视，孩子近视风险增加",
    "• 近视基因会影响眼球发育",
    "• 近视具有一定的遗传倾向",
    "• 但遗传不是唯一因素"
]

for i, point in enumerate(left_points):
    p = left_frame.add_paragraph()
    p.text = point
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(50, 50, 50)
    p.space_after = Pt(10)

# 右侧内容
right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.8), Inches(4.3), Inches(5))
right_frame = right_box.text_frame
right_frame.word_wrap = True

right_title = right_frame.paragraphs[0]
right_title.text = "环境因素"
right_title.font.size = Pt(28)
right_title.font.bold = True
right_title.font.color.rgb = RGBColor(34, 139, 34)
right_title.space_after = Pt(16)

right_points = [
    "• 长时间近距离用眼",
    "• 缺乏户外活动（每天至少2小时）",
    "• 不良用眼习惯（姿势不当、光线不足）",
    "• 电子设备使用过多",
    "• 学习压力大"
]

for i, point in enumerate(right_points):
    p = right_frame.add_paragraph()
    p.text = point
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(50, 50, 50)
    p.space_after = Pt(10)

# ========== 第4页：近视眼的形成过程 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
title_frame = title_box.text_frame
title_frame.text = "近视眼的形成过程"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(40)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(70, 130, 180)

# 添加流程图式内容
stages = [
    ("1. 正常状态", "光线准确聚焦在视网膜上"),
    ("2. 睫状肌紧张", "长时间近距离用眼，睫状肌持续收缩"),
    ("3. 眼轴增长", "眼球壁弹性改变，眼轴逐渐拉长"),
    ("4. 近视形成", "远处物体成像在视网膜前方")
]

y_pos = Inches(1.8)
for stage, desc in stages:
    # 阶段框
    stage_box = slide.shapes.add_textbox(Inches(0.5), y_pos, Inches(2.5), Inches(0.8))
    stage_frame = stage_box.text_frame
    stage_frame.text = stage
    stage_para = stage_frame.paragraphs[0]
    stage_para.font.size = Pt(22)
    stage_para.font.bold = True
    stage_para.font.color.rgb = RGBColor(255, 255, 255)
    stage_para.alignment = PP_ALIGN.CENTER

    # 背景
    bg = stage_box
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(70, 130, 180)

    # 描述
    desc_box = slide.shapes.add_textbox(Inches(3.2), y_pos + Inches(0.1), Inches(6.3), Inches(0.8))
    desc_frame = desc_box.text_frame
    desc_frame.text = desc
    desc_para = desc_frame.paragraphs[0]
    desc_para.font.size = Pt(20)
    desc_para.font.color.rgb = RGBColor(50, 50, 50)

    y_pos += Inches(1.2)

# ========== 第5页：预防近视的方法 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
title_frame = title_box.text_frame
title_frame.text = "如何预防近视？"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(40)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(70, 130, 180)

# 三栏布局
columns = [
    (Inches(0.5), "用眼习惯", [
        "• 保持正确读写姿势",
        "• 读书写字一尺远",
        "• 每用眼40分钟休息10分钟",
        "• 不要在光线昏暗处用眼"
    ]),
    (Inches(3.5), "户外活动", [
        "• 每天至少2小时户外活动",
        "• 户外光照有助于保护视力",
        "• 多看远处物体",
        "• 参加体育锻炼"
    ]),
    (Inches(6.5), "饮食作息", [
        "• 多吃富含维生素A的食物",
        "• 保证充足睡眠时间",
        "• 减少电子设备使用",
        "• 定期眼科检查"
    ])
]

for x, title, points in columns:
    # 标题框
    title_box = slide.shapes.add_textbox(x, Inches(1.8), Inches(3), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(24)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER

    # 背景
    fill = title_box.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(70, 130, 180)

    # 内容
    content_box = slide.shapes.add_textbox(x, Inches(2.5), Inches(3), Inches(4))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True

    for i, point in enumerate(points):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = point
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(8)

# ========== 第6页：总结 ==========
slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(slide_layout)

# 添加背景
shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(7.5))
fill = shape.fill
fill.solid()
fill.fore_color.rgb = RGBColor(70, 130, 180)

# 添加标题
title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(1.2))
title_frame = title_box.text_frame
title_frame.text = "总结"
title_para = title_frame.paragraphs[0]
title_para.font.size = Pt(48)
title_para.font.bold = True
title_para.font.color.rgb = RGBColor(255, 255, 255)
title_para.alignment = PP_ALIGN.CENTER

# 添加总结要点
summary_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(3.5))
summary_frame = summary_box.text_frame
summary_frame.word_wrap = True

summary_points = [
    "• 近视是可防可控的，关键在于预防",
    "• 养成良好用眼习惯至关重要",
    "• 保证充足的户外活动时间",
    "• 定期检查视力，早发现早矫正",
    "• 保护视力，从现在做起"
]

for i, point in enumerate(summary_points):
    if i == 0:
        p = summary_frame.paragraphs[0]
    else:
        p = summary_frame.add_paragraph()
    p.text = point
    p.font.size = Pt(26)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.space_after = Pt(18)
    p.alignment = PP_ALIGN.CENTER

# 保存演示文稿
output_file = "近视眼的形成.pptx"
prs.save(output_file)
print(f"PPT已创建成功: {output_file}")
print(f"共 {len(prs.slides)} 页")
