import json, re
import sys
R=(sys.argv[1] if len(sys.argv)>1 else '.').rstrip('/')+'/'
F=[
 dict(id='pet-adoption',kind='web',subject='web',title='寵物中途之家 PET ADOPTION',period='113-1 網頁設計期末專案',
  desc='多頁式寵物送養網站：首頁輪播與待領養動物、中途之家介紹、「幸福新開始」送養故事頁，以及登入、註冊頁。',
  tags=['HTML','CSS','JavaScript','多頁面'],thumb='img/hw/pet-adoption.jpg',
  demo='hw/web/113_1WebProject/WebDesignFinalProject113/index.html',folder='hw/web/113_1WebProject/WebDesignFinalProject113'),
 dict(id='ai-chat',kind='web',subject='web',title='校園 AI 助手 聊天介面原型',period='畢業專題前期',
  desc='畢業專題 SmartCampus 的前期介面原型：聊天頁、快捷提問、使用者資訊與對話紀錄側欄，另有登入與註冊頁。',
  tags=['HTML','CSS','UI 原型'],thumb='img/hw/ai-chat.jpg',
  demo='hw/web/test/test/chatPage/test.html',folder='hw/web/test/test'),
 dict(id='unocha',kind='web',subject='web',title='烏弄 UNOCHA 品牌頁面排版',period='網頁語法課程',
  desc='以茶飲品牌為主題的導覽列與主視覺排版練習，練習 Flex 版面與品牌風格呈現。',
  tags=['HTML','CSS','Flexbox'],thumb='img/hw/unocha.jpg',
  demo='hw/web/基礎網頁語法0518/烏弄_導覽列_web/nav.html',folder='hw/web/基礎網頁語法0518/烏弄_導覽列_web'),
 dict(id='signin',kind='web',subject='web',title='登入／註冊頁面設計',period='',
  desc='多種登入與註冊版型：三欄式社群登入頁、註冊表單、打字網站風格登入頁。',
  tags=['HTML','CSS','表單設計'],thumb='img/hw/signin.jpg',
  demo='hw/web/springVcantion/webPage/singInPage.html',folder='hw/web/springVcantion/webPage'),
 dict(id='css-anim',kind='web',subject='web',title='CSS3 動畫練習',period='網頁語法課程',icon='🐰',
  desc='8 個動畫範例：移動、反向、淡入淡出、縮放、旋轉、停在最後一格，以及滑鼠觸發的 transition。',
  tags=['CSS3','animation','transition'],
  demo='hw/web/基礎網頁語法0518/04_0530_web/06_css_旋轉動畫.html',folder='hw/web/基礎網頁語法0518/04_0530_web'),
 dict(id='monopoly',kind='code',subject='python',title='多執行緒大富翁（雙地圖版）',period='作業系統',icon='🎲',
  desc='兩位玩家各是一條執行緒、在台中與台北地圖上同時進行，另一條劇情執行緒觸發全場事件。用 Lock、RLock、Event、Queue 保護共享資料，可關掉鎖來示範競爭條件。附說明文件。',
  tags=['Python','threading','tkinter'],main='hw/python/作業系統多執行訓/monopoly_mt2.py',frm='def deposit_fund',folder='hw/python/作業系統多執行訓'),
 dict(id='1a2b',kind='code',subject='c',title='1A2B 猜數字遊戲',period='112-2 程式設計',icon='🔢',
  desc='經典 1A2B 猜數字：終端機版用 ncurses 做互動介面，另有 Qt 視窗版本，資料夾裡保留了多個版本的改進過程。',
  tags=['C++','ncurses','Qt'],main='hw/c/@Hw112_2/OneA2BGame/1a2b_2.cpp',folder='hw/c/@Hw112_2/OneA2BGame'),
 dict(id='maze',kind='code',subject='python',title='迷宮路徑搜尋（DFS）',period='資料結構',icon='🧩',
  desc='從文字檔讀入迷宮，用深度優先搜尋找出起點到終點的所有可行路徑。',
  tags=['Python','DFS','資料結構'],main='hw/python/data_structure/H1_2maze.py',folder='hw/python/data_structure'),
 dict(id='course',kind='code',subject='python',title='中科大課表爬蟲・衝堂過濾',period='',icon='📅',
  desc='用 requests 與 BeautifulSoup 抓取學校公開課表，逐步清理並輸出成 CSV，目標是幫選課時過濾衝堂。附說明文檔。',
  tags=['Python','爬蟲','BeautifulSoup','CSV'],main='hw/python/CourseSelectionSystem/chatch.py',frm='import requests',folder='hw/python/CourseSelectionSystem'),
 dict(id='android',kind='code',subject='java',title='Android App 作業',period='',icon='📱',
  desc='兩個 Android 作業：用 SQLite 做資料的新增、修改、刪除、查詢，以及把匯率存進資料庫的幣值換算器。包含 layout XML 與事件處理。',
  tags=['Java','Android','SQLite'],main='hw/java/android/h8_2/MainActivity.java',folder='hw/java/android'),
 dict(id='java-cal',kind='code',subject='java',title='Java AWT 計算機',period='',icon='🧮',
  desc='用 AWT 視窗元件做出的計算機，數字鍵、四則運算與事件處理；同資料夾還有 BMI 計算視窗。',
  tags=['Java','AWT','GUI'],main='hw/java/java809/cal.java',frm='public void actionPerformed',folder='hw/java/java809'),
 dict(id='csharp',kind='code',subject='c',title='C# 物件導向：類別與繼承',period='',
  desc='以 Shape、Rectangle 等類別練習繼承與虛擬方法覆寫，主控台輸入長寬並計算面積，附執行截圖。',
  tags=['C#','OOP','繼承'],thumb='img/hw/csharp.jpg',main='hw/c/cSharp/hw13/h13_1.cs',folder='hw/c/cSharp/hw13'),
 dict(id='verilog',kind='code',subject='verilog',title='Verilog 數位邏輯電路設計',period='2023 年 5–6 月',
  desc='每週一份電路設計（design）與測試程式（testbench），並附模擬波形截圖，從基本邏輯閘到組合電路。',
  tags=['SystemVerilog','testbench','波形模擬'],thumb='img/hw/verilog.jpg',main='hw/verilog/EX1_20230602/design.sv',folder='hw/verilog'),
 dict(id='pillbox',kind='doc',subject='competition',title='智慧藥盒用藥系統',period='2022 競賽作品',
  desc='技職校院大手攜小手智慧創新應用競賽佳作：系統架構圖、成果報告、海報與歷次修改紀錄。',
  tags=['競賽','系統設計','IoT'],thumb='img/hw/pillbox.jpg',main='hw/competition/智慧藥盒_2022-10-20/智慧藥盒用藥系統.pdf',folder='hw/competition/智慧藥盒_2022-10-20'),
]
import os
for f in F:
    for k in ('demo','main','folder'):
        if k in f: assert os.path.exists(R+f[k]), f[k]
    if f['kind']=='code':
        lines=open(R+f['main'],encoding='utf-8',errors='replace').read().splitlines()
        start=f.pop('frm',None)
        idx=next((i for i,l in enumerate(lines) if (start and start in l) or (not start and re.match(r'\s*(def |class |public |int main|std::string|void |module |static )',l))),0)
        body=[l.rstrip() for l in lines[idx:] if l.strip()]
        import textwrap
        f['snippet']=textwrap.dedent('\n'.join(x[:70] for x in body[:12]))
    if not f.get('period'): f.pop('period',None)
json.dump(F,open(R+'hw/featured.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(f'精選作品 {len(F)} 件，已寫入 hw/featured.json')
