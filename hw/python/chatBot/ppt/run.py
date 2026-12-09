from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# 建立新的簡報
prs = Presentation()
slide_layout = prs.slide_layouts[5]  # 空白版型

# ----------- 第一頁：聊天與紀錄儲存 -----------
slide1 = prs.slides.add_slide(slide_layout)
shapes1 = slide1.shapes
title1 = shapes1.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
frame1 = title1.text_frame
frame1.text = "聊天與紀錄儲存：細部規劃"

data1 = [
    ["子項目", "說明"],
    ["訪客識別規劃", "是否需登入使用？是否記錄 IP / 時間戳？"],
    ["聊天內容儲存設計", "每筆聊天包含：問題、回答、時間、使用者代碼"],
    ["問題格式處理", "處理錯字、模糊問題、關鍵字拆解"],
    ["回答機制", "是否可提供回饋按鈕：有幫助 / 沒幫助"],
    ["錯誤處理設計", "API 錯誤提示、自動重試"],
    ["儲存架構", "本地或雲端儲存？是否分離問題與回答"],
    ["問題記錄查詢", "使用者是否可查詢紀錄？是否有搜尋功能"],
]

rows1, cols1 = len(data1), len(data1[0])
table1 = shapes1.add_table(rows1, cols1, Inches(0.3), Inches(0.8), Inches(9), Inches(4.5)).table

# 設定欄寬
table1.columns[0].width = Inches(2.5)
table1.columns[1].width = Inches(6.0)

# 填入資料與字體大小
for i, row in enumerate(data1):
    for j, text in enumerate(row):
        cell = table1.cell(i, j)
        cell.text = text
        for paragraph in cell.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(14)
        if i == 0:
            for run in table1.cell(i, j).text_frame.paragraphs[0].runs:
                run.font.bold = True

# ----------- 第二頁：後台紀錄 -----------
slide2 = prs.slides.add_slide(slide_layout)
shapes2 = slide2.shapes
title2 = shapes2.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.5))
frame2 = title2.text_frame
frame2.text = "後台紀錄：細部規劃"

data2 = [
    ["子項目", "說明"],
    ["流量紀錄儀表板", "每日使用次數、熱門時間區段"],
    ["問題分類規劃", "FAQ 分類（如課程、註冊等）"],
    ["回答成功率追蹤", "提供正確率標記或使用者回饋"],
    ["未命中問題收集", "建立「未知問題清單」供擴充"],
    ["訪客使用統計", "登入/未登入比例，提問者身份"],
    ["紀錄匯出功能", "可匯出成 CSV / Excel 供報告用"],
    ["管理者權限設計", "手動分類問題、補充答案等"],
]

rows2, cols2 = len(data2), len(data2[0])
table2 = shapes2.add_table(rows2, cols2, Inches(0.3), Inches(0.8), Inches(9), Inches(4.5)).table

table2.columns[0].width = Inches(2.5)
table2.columns[1].width = Inches(6.0)

for i, row in enumerate(data2):
    for j, text in enumerate(row):
        cell = table2.cell(i, j)
        cell.text = text
        for paragraph in cell.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(14)
        if i == 0:
            for run in table2.cell(i, j).text_frame.paragraphs[0].runs:
                run.font.bold = True

# ----------- 儲存簡報 -----------
pptx_path = "聊天與後台紀錄_細部規劃.pptx"
prs.save(pptx_path)
pptx_path

