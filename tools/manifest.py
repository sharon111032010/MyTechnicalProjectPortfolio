import os, json, re, sys
root = sys.argv[1]  # site root
hw = os.path.join(root, 'hw')
SUBJ = [
 ("c","C / C++ 程式設計","程式設計、進階程式設計的每週作業、期中考，以及 C#、LeetCode 練習"),
 ("java","Java 程式設計","Java 課堂練習、OCP 808 認證準備、Android 與 Eclipse 專案"),
 ("python","Python","資料結構、資訊安全、多媒體程式設計、作業系統多執行緒、人工智慧、選課系統、聊天機器人等"),
 ("web","網頁設計","HTML/CSS 基礎、網頁設計期末專案、Angular 與 RxJS 練習"),
 ("verilog","數位邏輯 Verilog","2023 年 5–6 月數位邏輯課堂練習與考試"),
 ("database","資料庫","資料庫課程練習"),
 ("linux","Linux","Linux 指令與腳本練習"),
 ("competition","競賽：智慧藥盒","2022 年智慧藥盒競賽作品：系統架構、海報、成果報告"),
]
def label(name):
    m = re.match(r'(?i)ex(\d)_(\d{4})(\d\d)(\d\d)$', name)
    if m: return f"{m[2]}/{m[3]}/{m[4]} 練習 {m[1]}"
    return name
def walk(p, rel):
    items=[]
    for n in sorted([x for x in os.listdir(p) if x!="_index.json"], key=lambda s:(not os.path.isdir(os.path.join(p,s)), s.lower())):
        fp=os.path.join(p,n); r=rel+'/'+n
        if os.path.isdir(fp):
            ch=walk(fp,r)
            if ch: items.append({"n":n,"c":ch})
        else:
            items.append({"n":n,"s":os.path.getsize(fp)})
    return items
def count(t): return sum(count(x["c"]) if "c" in x else 1 for x in t)
summary=[]
for sid,name,desc in SUBJ:
    t=walk(os.path.join(hw,sid),'hw/'+sid)
    for x in t:
        if "c" in x: x["l"]=label(x["n"])
    json.dump({"id":sid,"name":name,"tree":t},open(os.path.join(hw,sid,'_index.json'),'w'),ensure_ascii=False,separators=(',',':'))
    summary.append({"id":sid,"name":name,"desc":desc,"files":count(t),"folders":[x.get("l",x["n"]) for x in t if "c" in x]})
json.dump(summary,open(os.path.join(hw,'summary.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps([(s["id"],s["files"],len(s["folders"])) for s in summary],ensure_ascii=False))
