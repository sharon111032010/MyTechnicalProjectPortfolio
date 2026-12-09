import pandas as pd
import re

# 讀取 CSV，空白欄位當NaN
df = pd.read_csv('courses_formatted.csv', dtype=str)


# 用前向填充，將課程代碼等欄位空白部分填補上方有效值（同一課程）
cols_to_fill = ['課程代碼', '開課班級', '課程名稱', '修別', '時數/學分', '選課人數', '教師', '人數限制', '開放外系']
df[cols_to_fill] = df[cols_to_fill].ffill()

# 針對節次欄，拆分星期與節次文字
df['星期'] = df['節次'].str.extract(r'(星期.)')
def expand_section(s):
    if pd.isna(s):
        return ''
    # 去除「星期X第」及「節」字
    s = re.sub(r'星期.第', '', s)
    s = s.replace('節', '')
    # 將區間格式「５～７」轉成「567」
    def replace_range(m):
        start = int(m.group(1))
        end = int(m.group(2))
        return ''.join(str(i) for i in range(start, end+1))
    s = re.sub(r'(\d)～(\d)', replace_range, s)
    return s

df['節次'] = df['節次'].apply(expand_section)

# 重新排列欄位順序（可調整）
df = df[['課程代碼', '開課班級', '課程名稱', '修別', '時數/學分', '選課人數', '教師', '人數限制', '開放外系', '星期', '節次', '教室']]

# 將同一課程的星期、節次、教室合併，分行用逗號隔開
grouped = df.groupby(['課程代碼', '開課班級', '課程名稱', '修別', '時數/學分', '選課人數', '教師', '人數限制', '開放外系']).agg({
    '星期': lambda x: ','.join(x),
    '節次': lambda x: ','.join(x),
    '教室': lambda x: ','.join(x)
}).reset_index()

# 如果要把星期、節次、教室變成列表（字串），可以直接用逗號分隔
# print(grouped.head())

# 存檔
grouped.to_csv('courses_merged.csv', index=False, encoding='utf-8-sig')

print("處理完成，結果存為 courses_merged.csv")
