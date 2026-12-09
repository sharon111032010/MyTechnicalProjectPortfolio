"""作業參考範本：台股到點提醒（用台積電 2330 為例）。

這只是「結構範本」 — 真正交作業時請挑一個你自己感興趣的主題與 API。
每一份解答的骨架都長這樣：

    1) 呼叫一個外部 API 拿資料
    2) 取出你關心的欄位
    3) 用 if 判斷條件
    4) 條件成立才推 Discord 通知

這個範例使用台灣證券交易所（TWSE）官方公開 API：
    https://mis.twse.com.tw/stock/api/getStockInfo.jsp
免註冊、不需 API Key。

注意：TWSE 的「現價」只在開盤時段（週一至週五 9:00–13:30）有資料；
非開盤時段會自動退回顯示前一日收盤價。
"""

# 引入 requests 套件
import requests


# Discord webhook 網址
WEBHOOK_URL = "https://discord.com/api/webhooks/1500701354132508753/WUom_sulqz6jX21n2lDBZc7lJBTHOh6_3XTmO2CmuVgg9h74ghv5WjxSN7CCQa4AAYvt"

# 想監控的股票代號（4 碼數字）
# 例：2330 台積電、0050 元大台灣50、2317 鴻海、3008 大立光
STOCK_CODE = "2330"

# 觸發提醒的門檻價（單位：新台幣）
# 預設：價格「高於」這個值就推 →「漲到目標價」提醒
# 想改成「跌破」提醒，把下方 main() 裡的 > 換成 < 即可
# 提示：台積電目前約 2,100 元上下，把門檻設在 2000 表示第一次跑就會觸發；
#       想看「沒推」的效果，把這裡改成 3000 再跑一次。
PRICE_THRESHOLD = 2000.0


def fetch_stock_info(code: str) -> dict:
    """呼叫 TWSE API，回傳指定股票的即時資訊（dict）。"""
    # TWSE 公開的「個股即時行情」端點
    url = "https://mis.twse.com.tw/stock/api/getStockInfo.jsp"
    # 參數：ex_ch 是「上市/櫃別_股票代號.tw」，json=1 表示要 JSON 格式
    # tse_ 開頭代表上市股票（櫃買中心是 otc_）
    params = {"ex_ch": f"tse_{code}.tw", "json": "1"}
    # 加上 User-Agent，避免被當成爬蟲擋掉
    headers = {"User-Agent": "Mozilla/5.0"}
    # 發送 GET 請求
    resp = requests.get(url, params=params, headers=headers, timeout=10)
    # 確保 HTTP 回應正常
    resp.raise_for_status()
    # 解析 JSON
    data = resp.json()
    # msgArray 是一個 list，第 [0] 個元素就是這支股票的資料
    return data["msgArray"][0]


def parse_price(info: dict) -> tuple[str, float]:
    """從股票資訊裡挖出名稱與目前價格（盤後退回顯示昨日收盤）。"""
    # n 欄位是公司簡稱
    name = info["n"]
    # z 欄位是最新成交價；盤後或沒成交時會是 "-"
    latest = info.get("z", "-")
    if latest == "-" or latest == "":
        # 用 y（昨日收盤價）當作 fallback，至少有個數字可以比
        price_str = info.get("y", "0")
    else:
        price_str = latest
    # 字串轉成 float 才能跟門檻做大小比較
    price = float(price_str)
    return name, price


def push_to_discord(message: str) -> None:
    """送一則訊息到 Discord。"""
    payload = {"content": message}
    resp = requests.post(WEBHOOK_URL, json=payload, timeout=10)
    resp.raise_for_status()


def main() -> None:
    # 步驟 1：呼叫 TWSE API
    info = fetch_stock_info(STOCK_CODE)
    # 步驟 2：解析出名稱與價格
    name, price = parse_price(info)

    # 不論有沒有要推都先印出來，方便確認程式有跑、抓到的數字對不對
    print(f"{name}（{STOCK_CODE}）目前股價：{price} 元")

    # 步驟 3：條件判斷
    # 想改成「跌破提醒」就把這裡的 > 換成 <
    if price > PRICE_THRESHOLD:
        # 步驟 4：組訊息並推播
        msg = (
            f"📈 {name}（{STOCK_CODE}）漲到 {price} 元！"
            f"超過你設定的目標價 {PRICE_THRESHOLD} 元。"
        )
        push_to_discord(msg)
        print(f"已推播：{msg}")
    else:
        # 沒到門檻就跳過，不打擾使用者
        print(f"未達門檻（{PRICE_THRESHOLD} 元），不推播。")


if __name__ == "__main__":
    main()
