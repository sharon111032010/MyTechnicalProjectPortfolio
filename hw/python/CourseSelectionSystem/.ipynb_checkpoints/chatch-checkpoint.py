'''
https://aisap.nutc.edu.tw/public/day/course_list.aspx?sem=1132
https://aisap.nutc.edu.tw/public/day/course_list.aspx?sem=1132
https://aisap.nutc.edu.tw/public/day/course_list.aspx?sch_dep=1&sem=1132&sch_type=0&weekday=1&start_section=1&end_section=4
https://aisap.nutc.edu.tw/public/day/course_list.aspx?sch_dep=1&sem=1132&sch_type=0&weekday=1&start_section=1&end_section=1

https://aisap.nutc.edu.tw/public/day/course_list.aspx?sch_dep=1&sem=1132&sch_type=0&weekday=1&start_section=1&end_section=1&_p=2
'''
url = ""



import requests
from bs4 import BeautifulSoup
import csv
import time

# 基本設定
base_url = "https://aisap.nutc.edu.tw/public/day/course_list.aspx"
params = {
    'sch_dep': 1,
    'sem': 1132,
    'sch_type': 0,
    'weekday': 1,
    'start_section': 1,
    'end_section': 1,
    '_p': 1
}

# 模擬標頭（避免被擋）
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

all_courses = []

# 遞迴抓取所有頁數
while True:
    print(f"抓取第 {params['_p']} 頁...")
    res = requests.get(base_url, params=params, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    table = soup.find("table", class_="grid_view")
    if not table:
        print("未找到課表，可能已抓完或頁面錯誤")
        break

    rows = table.find_all("tr")[1:]  # 跳過表頭

    for row in rows:
        cols = row.find_all("td")
        if not cols:
            continue
        course = {
            '課程代碼': cols[1].text.strip(),
            '開課班級': cols[2].text.strip(),
            '課程名稱': cols[3].text.strip(),
            '上課時間/教室': cols[5].text.strip(),
            '修別': cols[6].text.strip(),
            '時數/學分': cols[7].text.strip(),
            '選課人數': cols[8].text.strip(),
            '教師': cols[9].text.strip(),
            '人數限制': cols[10].text.strip(),
            '開放外系': cols[11].text.strip()
        }
        all_courses.append(course)

    # 確認是否還有「下一頁」
    next_link = soup.find("div", class_="page").find("a", string="下一頁")
    if not next_link:
        break
    else:
        params['_p'] += 1
        time.sleep(1)  # 禮貌性等待

# 寫入 CSV
with open("courses.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=all_courses[0].keys())
    writer.writeheader()
    writer.writerows(all_courses)

print(f"已完成，總共抓取 {len(all_courses)} 筆課程，儲存為 courses.csv")

