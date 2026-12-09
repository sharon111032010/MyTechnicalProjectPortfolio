from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.dml.color import RGBColor

# 建立簡報
prs = Presentation()
slide_layout = prs.slide_layouts[5]  # 空白投影片

# 新增標題投影片
title_slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(title_slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "專題行程表：校園機器人服務問答"
subtitle.text = "展示目前進度與後續規劃"

# 新增行程表頁面
slide = prs.slides.add_slide(slide_layout)
shapes = slide.shapes

# 標題
title_shape = shapes.title
title_shape = shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
frame = title_shape.text_frame
frame.text = "📋 專題行程規劃表"

# 表格資料
data = [
    ["階段", "內容", "狀態", "預定時間"],
    ["規劃階段", "發想專題題目與目標", "✅ 已完成", "4/10 ~ 4/15"],
    ["規劃階段", "分析使用者需求", "✅ 已完成", "4/15 ~ 4/20"],
    ["規劃階段", "功能規劃", "✅ 已完成", "4/20 ~ 4/28"],
    ["設計階段", "畫流程圖、介面圖", "✅ 已完成", "4/28 ~ 5/05"],
    ["設計階段", "Figma 原型設計", "🟡 進行中", "5/06 ~ 6/01"],
    ["設計階段", "顏色與排版定案", "✅ 已完成", "5/10 ~ 5/15"],
    ["開發階段", "切版（Angular + CSS）", "🟡 進行中", "6/01 ~ 6/25"],
    ["開發階段", "登入/註冊功能", "🔲 預期", "6/26 ~ 7/10"],
    ["開發階段", "串接 API", "🔲 預期", "7/11 ~ 7/25"],
    ["開發階段", "聊天與紀錄儲存", "🔲 預期", "7/26 ~ 8/10"],
    ["開發階段", "成績查詢功能", "🔲 預期", "8/11 ~ 8/25"],
    ["測試階段", "測試與除錯", "🔲 預期", "8/26 ~ 9/01"],
    ["整合與報告", "撰寫報告與簡報", "🔲 預期", "9/01 ~ 9/15"],
    ["成果展示", "專題發表", "🔲 預期", "9/16"],
]

# 新增表格
rows, cols = len(data), len(data[0])
left = Inches(0.3)
top = Inches(0.8)
width = Inches(9)
height = Inches(0.8)
table = shapes.add_table(rows, cols, left, top, width, height).table

# 設定欄寬
table.columns[0].width = Inches(1.5)
table.columns[1].width = Inches(3.5)
table.columns[2].width = Inches(1.3)
table.columns[3].width = Inches(2.0)

# 填入資料與設定樣式
for i, row in enumerate(data):
    for j, cell_text in enumerate(row):
        cell = table.cell(i, j)
        cell.text = cell_text
        for paragraph in cell.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(14)
        # 首欄加粗
        if i == 0:
            for run in table.cell(i, j).text_frame.paragraphs[0].runs:
                run.font.bold = True

# 儲存簡報
#pptx_path = "/mnt/data/校園機器人服務問答_專題行程簡報.pptx"
pptx_path = '校園機器人服務問答_專題行程簡報.pptx'

prs.save(pptx_path)
pptx_path

