import pandas as pd

# 讀入原始 CSV 檔
df = pd.read_csv("courses.csv")

# 存放轉換後資料列
new_rows = []

# 逐筆處理資料
for _, row in df.iterrows():
    times_rooms = row['上課時間/教室'].split(' / ')
    
    # 第一筆保留課程代碼
    for i, tr in enumerate(times_rooms):
        if '(' in tr and ')' in tr:
            period = tr.split('(')[0].strip()
            room = tr.split('(')[1].replace(')', '').strip()
        else:
            period = tr.strip()
            room = ''
        
        new_row = {
            '課程代碼': row['課程代碼'] if i == 0 else '',  # 只保留第一筆
            '開課班級': row['開課班級'] if i == 0 else '',
            '課程名稱': row['課程名稱'] if i == 0 else '',
            '修別': row['修別'] if i == 0 else '',
            '時數/學分': row['時數/學分'] if i == 0 else '',
            '選課人數': row['選課人數'] if i == 0 else '',
            '教師': row['教師'] if i == 0 else '',
            '人數限制': row['人數限制'] if i == 0 else '',
            '開放外系': row['開放外系'] if i == 0 else '',
            '節次': period,
            '教室': room
        }
        new_rows.append(new_row)

# 轉成新的 DataFrame
new_df = pd.DataFrame(new_rows)

# 儲存成 CSV 檔
new_df.to_csv("courses_formatted.csv", index=False, encoding='utf-8-sig')

print("課程表轉換完成，結果已儲存為 courses_formatted.csv")
