"""
多執行緒大富翁 Multi-Thread Monopoly（雙地圖版）
==================================================
執行：python monopoly_mt.py   （只用 Python 內建模組，不用 pip 安裝任何套件）

畫面：左邊 = 玩家A 在「台中」地圖；右邊 = 玩家B 在「台北」地圖。
      兩人各走各的地圖、各買各的地，比誰先賺到目標金額或先繞完指定圈數。

【多執行緒設計重點（展示用）】
1. Thread-玩家A / Thread-玩家B：每位玩家是一條獨立執行緒，在自己的地圖上
   「思考 → 擲骰 → 移動 → 處理格子」，兩人同時進行、互不等待（不是輪流制）。
2. Thread-劇情：第三條執行緒，每隔幾秒觸發全場劇情（颱風、房市漲跌、振興券…），
   同時影響兩張地圖 → 會和玩家執行緒搶同一份共享資料。
3. 主執行緒（GUI）：tkinter 不是 thread-safe，只有主執行緒能碰畫面。
   背景執行緒只改「遊戲狀態」並把訊息丟進 queue.Queue，GUI 每 50ms 用 after() 讀取並重畫。
4. threading.RLock：保護現金、地產等共享狀態（機會/命運卡會讓兩人互相轉帳）。
5. threading.Lock + 「公共基金」：兩張地圖共用同一個基金，示範競爭條件（Race Condition）。
   取消勾選「使用 Lock 保護公共基金」後，多條執行緒同時「讀取 → 處理 → 寫回」，
   就會發生更新遺失，畫面上的「遺失金額」會變成紅色。
6. threading.Event：pause（暫停/繼續）與 stop（遊戲結束、重新開始）通知所有執行緒。
"""

import collections
import queue
import random
import sys
import threading
import time
import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox, ttk

# ───────────────────────── 遊戲參數 ─────────────────────────
GRID = 7            # 7x7 外圈 = 24 格
CELL = 70           # 每格像素
START_MONEY = 1500
SALARY = 200        # 經過起點領薪水（另外自己所有地產會各收一次租金）
MANAGE_FEE = 10     # 每回合繳給公共基金的管理費


def make_map(names_prices):
    """依固定格子類型順序，把地名套進去，產生一張 24 格地圖。"""
    layout = ["start", "prop", "chance", "prop", "tax", "prop", "story", "prop", "fate",
              "prop", "fund", "prop", "rest", "prop", "chance", "prop", "tax", "prop",
              "story", "prop", "fate", "prop", "fund", "prop"]
    fixed = {"start": "起點", "chance": "機會", "fate": "命運", "story": "隨機劇情",
             "fund": "公共基金", "rest": "休息站"}
    taxes = iter([("所得稅", 120), ("豪宅稅", 200)])
    props = iter(names_prices)
    tiles = []
    for t in layout:
        if t == "prop":
            name, price = next(props)
            tiles.append({"name": name, "type": t, "price": price, "rent": int(price * 0.16)})
        elif t == "tax":
            name, amt = next(taxes)
            tiles.append({"name": name, "type": t, "amount": amt})
        elif t == "fund":
            tiles.append({"name": fixed[t], "type": t, "amount": 80})
        else:
            tiles.append({"name": fixed[t], "type": t})
    return tiles


MAP_TAICHUNG = make_map([
    ("逢甲夜市", 200), ("一中街", 220), ("台中車站", 260), ("審計新村", 280),
    ("勤美誠品", 300), ("草悟道", 320), ("秋紅谷", 340), ("國家歌劇院", 380),
    ("高鐵台中站", 400), ("彩虹眷村", 420), ("高美濕地", 450), ("台中港", 500)])
MAP_TAIPEI = make_map([
    ("士林夜市", 200), ("西門町", 230), ("華山1914", 250), ("松山文創", 280),
    ("中正紀念堂", 300), ("台北車站", 330), ("北投溫泉", 340), ("淡水老街", 360),
    ("大安公園", 400), ("信義商圈", 430), ("南港展覽館", 460), ("台北101", 520)])
N_TILES = 24

TILE_COLORS = {
    "start": "#ffe08a", "prop": "#ffffff", "chance": "#ffd3a8", "fate": "#d8c8ff",
    "tax": "#ffc4c4", "story": "#c8f0d0", "fund": "#c8e6ff", "rest": "#eeeeee",
}

CHANCE = [
    ("中發票二獎，獲得 $200", "money", 200),
    ("期末專題拿到 A+，獎學金 $300", "money", 300),
    ("前進 3 步", "move", 3),
    ("搭高鐵直達第 17 格", "goto", 17),
    ("直接回到起點，領薪水", "goto", 0),
    ("幫同學 debug，收到紅包 $100", "money", 100),
    ("對手請你喝珍奶，對手付你 $50", "from_other", 50),
]
FATE = [
    ("手機摔壞，維修費 $150", "money", -150),
    ("超速罰單 $100", "money", -100),
    ("後退 3 步", "move", -3),
    ("感冒在家，休息一回合", "rest", 1),
    ("請對手吃宵夜，付給對手 $80", "to_other", 80),
    ("繳交學雜費 $200", "money", -200),
    ("在路上撿到 $50", "money", 50),
]
STORIES = [
    ("遇到街頭藝人表演，打賞 $30", -30),
    ("接到外包案，寫 Python 賺了 $250", 250),
    ("被詐騙電話騙走 $200…記得打 165！", -200),
    ("電腦主機板燒掉，維修 $120", -120),
    ("參加黑客松拿到第二名，獎金 $300", 300),
    ("夜市套圈圈套中大獎，轉賣得 $80", 80),
    ("投資加密貨幣，結果……", None),   # None = 隨機盈虧
]


def cell_xy(i):
    """格子編號 → 棋盤上的 (col, row)，從左上角順時針。"""
    if i <= 6:
        return i, 0
    if i <= 12:
        return 6, i - 6
    if i <= 18:
        return 18 - i, 6
    return 0, 24 - i


# ───────────────────────── 共享遊戲狀態 ─────────────────────────
class Game:
    def __init__(self, target_money, target_laps, log_q):
        self.lock = threading.RLock()        # 保護現金與地產
        self.fund_lock = threading.Lock()    # 保護公共基金（可關掉示範競爭條件）
        self.stat_lock = threading.Lock()    # 只用來記「應有金額」
        self.pause = threading.Event()
        self.pause.set()                     # set = 執行中
        self.stop = threading.Event()
        self.speed = 1.0
        self.use_fund_lock = True

        self.fund = 0
        self.fund_expected = 0
        self.rent_bonus = 1.0
        self.target_money = target_money
        self.target_laps = target_laps
        self.winner = None
        self.win_reason = ""
        self.last_global_event = "（尚未發生）"
        self.log_q = log_q
        self.players = []
        self.story = None

    def log(self, msg, tag=None):
        """執行緒安全的 log：只丟進 queue，由 GUI 執行緒顯示。"""
        self.log_q.put((time.strftime("%H:%M:%S"), threading.current_thread().name, msg, tag))

    def nap(self, sec):
        """會配合暫停與速度的 sleep；遊戲結束時立即返回。"""
        t = sec / max(self.speed, 0.1)
        while t > 0 and not self.stop.is_set():
            if not self.pause.wait(0.1):
                continue
            d = min(0.05, t)
            time.sleep(d)
            t -= d

    # ---- 公共基金：競爭條件示範 ----
    def deposit_fund(self, amount, who=None):
        if self.use_fund_lock:
            acquire_showing_state(self.fund_lock, who, "等待【基金鎖】…")
            try:
                self._deposit_unsafe(amount, who)
            finally:
                self.fund_lock.release()
        else:
            self._deposit_unsafe(amount, who)
        with self.stat_lock:                      # 存款完成後才記入「應有金額」
            self.fund_expected += amount

    def _deposit_unsafe(self, amount, who):
        if who:
            who.state = f"存入基金 ${amount}（讀取→處理→寫回）"
        current = self.fund                       # 1. 讀取
        time.sleep(random.uniform(0.08, 0.2))     # 2. 模擬銀行處理（此時其他執行緒可能插隊）
        self.fund = current + amount              # 3. 寫回

    def set_winner(self, player, reason):
        with self.lock:
            if self.winner is None:
                self.winner = player
                self.win_reason = reason
                self.stop.set()
                self.log(f"🏆 {player.pname} 獲勝！（{reason}）", "win")


def acquire_showing_state(lock, who, waiting_text):
    """先嘗試不阻塞取得鎖；拿不到就把狀態顯示為『等待鎖』再阻塞等待。"""
    if lock.acquire(blocking=False):
        return
    old = None
    if who:
        old = who.state
        who.state = waiting_text
        who.wait_count += 1
    lock.acquire()
    if who:
        who.state = old


# ───────────────────────── 玩家執行緒 ─────────────────────────
class PlayerThread(threading.Thread):
    def __init__(self, game, pid, pname, color, think, tiles, city):
        super().__init__(name=f"Thread-{pname}", daemon=True)
        self.g = game
        self.pid = pid
        self.pname = pname
        self.color = color
        self.think = think
        self.tiles = tiles          # 這位玩家自己的地圖
        self.city = city
        self.owned = [False] * N_TILES
        self.level = [0] * N_TILES  # 房子數 0~3
        self.pos = 0
        self.money = START_MONEY
        self.laps = 0
        self.turns = 0
        self.skip = 0
        self.dice = (1, 1)
        self.state = "等待開始"
        self.wait_count = 0
        self.recent = collections.deque(maxlen=4)   # 地圖中央顯示的最近事件

    @property
    def other(self):
        return self.g.players[1 - self.pid]

    def log(self, msg):
        self.recent.append(msg)
        self.g.log(f"{self.pname}：{msg}", f"p{self.pid}")

    def rent_of(self, idx):
        return int(self.tiles[idx]["rent"] * (1 + self.level[idx] * 0.9) * self.g.rent_bonus)

    def run(self):
        self.log(f"執行緒啟動（ident={threading.get_ident()}）")
        while not self.g.stop.is_set():
            self.play_turn()
        self.state = "執行緒結束"

    # ---- 一個回合 ----
    def play_turn(self):
        g = self.g
        self.turns += 1
        self.state = "思考中…"
        g.nap(random.uniform(0.3, 1.0) * self.think)
        if g.stop.is_set():
            return

        if self.skip > 0:
            self.skip -= 1
            self.state = "休息中 😴"
            self.log("休息一回合")
            g.nap(1.2)
            return

        self.state = "擲骰子 🎲"
        for _ in range(8):                       # 骰子滾動動畫
            self.dice = (random.randint(1, 6), random.randint(1, 6))
            g.nap(0.06)
        d1, d2 = random.randint(1, 6), random.randint(1, 6)
        self.dice = (d1, d2)
        self.log(f"擲出 {d1} + {d2} = {d1 + d2}")

        self.walk(d1 + d2)
        if g.stop.is_set():
            return
        self.resolve(depth=0)
        if g.stop.is_set():
            return

        # 每回合繳管理費到「兩張地圖共用」的公共基金 → 競爭條件示範點
        self.pay(MANAGE_FEE)
        g.deposit_fund(MANAGE_FEE, self)
        self.check_win()

    def walk(self, steps):
        self.state = f"{'前進' if steps > 0 else '後退'} {abs(steps)} 步"
        direction = 1 if steps > 0 else -1
        for _ in range(abs(steps)):
            if self.g.stop.is_set():
                return
            self.pos = (self.pos + direction) % N_TILES
            if direction == 1 and self.pos == 0:
                with self.g.lock:
                    self.laps += 1
                    income = sum(self.rent_of(i) for i in range(N_TILES) if self.owned[i])
                    self.money += SALARY + income
                self.log(f"經過起點，第 {self.laps} 圈：薪水 ${SALARY} + 房租收入 ${income}")
            self.g.nap(0.17)

    # ---- 處理落腳格 ----
    def resolve(self, depth):
        g = self.g
        tile = self.tiles[self.pos]
        t = tile["type"]
        self.state = f"處理【{tile['name']}】"
        g.nap(0.3)

        if t == "prop":
            self.handle_property()
        elif t in ("chance", "fate"):
            text, kind, val = random.choice(CHANCE if t == "chance" else FATE)
            self.log(f"{'機會' if t == 'chance' else '命運'}：「{text}」")
            if kind == "money":
                if val >= 0:
                    with g.lock:
                        self.money += val
                else:
                    self.pay(-val)
            elif kind == "move" and depth == 0:
                self.walk(val)
                self.resolve(depth + 1)
            elif kind == "goto" and depth == 0:
                self.walk((val - self.pos) % N_TILES or N_TILES)
                if val != 0:
                    self.resolve(depth + 1)
            elif kind == "rest":
                self.skip += val
            elif kind == "from_other":          # 跨執行緒轉帳
                self.other.pay(val, to=self)
            elif kind == "to_other":
                self.pay(val, to=self.other)
        elif t == "story":
            text, val = random.choice(STORIES)
            if val is None:
                val = random.choice([-300, -150, 200, 400])
                text += ("大賺 $%d！🚀" % val) if val > 0 else ("慘賠 $%d 📉" % -val)
            self.log(f"📖 {text}")
            if val >= 0:
                with g.lock:
                    self.money += val
            else:
                self.pay(-val)
        elif t in ("tax", "fund"):
            amt = tile["amount"]
            self.log(f"{tile['name']}：繳 ${amt} 到公共基金")
            self.pay(amt)
            g.deposit_fund(amt, self)
        elif t == "rest":
            self.log("到休息站喝杯咖啡 ☕，下回合暫停")
            self.skip += 1

    def handle_property(self):
        """自己地圖上的地：沒買過就考慮買；買過就收租金，還可以加蓋房子（投資）。"""
        g = self.g
        idx = self.pos
        tile = self.tiles[idx]
        acquire_showing_state(g.lock, self, "等待【遊戲狀態鎖】…")
        try:
            if not self.owned[idx]:
                if self.money - tile["price"] >= 150 and random.random() < 0.85:
                    self.money -= tile["price"]
                    self.owned[idx] = True
                    self.log(f"買下【{tile['name']}】${tile['price']}")
                else:
                    self.log(f"考慮後沒買【{tile['name']}】")
            else:
                rent = self.rent_of(idx)
                self.money += rent
                self.log(f"【{tile['name']}】收租金 +${rent}")
                cost = tile["price"] // 2
                if self.level[idx] < 3 and self.money - cost >= 200 and random.random() < 0.7:
                    self.money -= cost
                    self.level[idx] += 1
                    self.log(f"【{tile['name']}】加蓋第 {self.level[idx]} 棟房子（${cost}）")
        finally:
            g.lock.release()

    # ---- 金錢 ----
    def pay(self, amount, to=None):
        g = self.g
        with g.lock:
            self.money -= amount
            if to is not None:
                to.money += amount
            if self.money < 0:
                self.liquidate()
            if self.money < 0 and g.winner is None:
                self.log("💸 破產了！")
                g.set_winner(self.other, f"{self.pname} 破產")

    def liquidate(self):
        """現金不足時自動變賣地產（呼叫時已持有 g.lock；RLock 可重入）。"""
        for idx in range(N_TILES):
            if self.money >= 0:
                break
            if self.owned[idx]:
                value = int(self.tiles[idx]["price"] * (1 + self.level[idx] * 0.5) / 2)
                self.owned[idx] = False
                self.level[idx] = 0
                self.money += value
                self.log(f"現金不足，變賣【{self.tiles[idx]['name']}】得 ${value}")

    def check_win(self):
        if self.money >= self.g.target_money:
            self.g.set_winner(self, f"現金達到 ${self.g.target_money}")
        elif self.laps >= self.g.target_laps:
            self.g.set_winner(self, f"率先繞完 {self.g.target_laps} 圈")


# ───────────────────────── 劇情執行緒 ─────────────────────────
class StoryThread(threading.Thread):
    def __init__(self, game):
        super().__init__(name="Thread-劇情", daemon=True)
        self.g = game
        self.pname = "劇情"
        self.state = "等待開始"
        self.wait_count = 0
        self.count = 0

    def run(self):
        g = self.g
        while not g.stop.is_set():
            self.state = "倒數下一個劇情…"
            g.nap(random.uniform(5, 9))
            if g.stop.is_set():
                break
            self.state = "觸發全場劇情！"
            self.count += 1
            random.choice([self.typhoon, self.boom, self.bubble, self.voucher,
                           self.crash, self.audit])()
            g.nap(0.8)
        self.state = "執行緒結束"

    def announce(self, text):
        self.g.last_global_event = text
        self.g.log(f"🌏 全場劇情：{text}", "story")
        for p in self.g.players:
            p.recent.append(f"🌏 {text}")

    def typhoon(self):
        g = self.g
        with g.lock:
            for p in g.players:
                cost = sum(30 + 20 * p.level[i] for i in range(N_TILES) if p.owned[i])
                if cost:
                    p.pay(cost)
            self.announce("颱風來襲 每塊地修繕 $30、每棟房子 $20")

    def boom(self):
        with self.g.lock:
            self.g.rent_bonus = min(2.0, self.g.rent_bonus * 1.15)
            self.announce(f"房市大漲 租金倍率 ×{self.g.rent_bonus:.2f}")

    def bubble(self):
        with self.g.lock:
            self.g.rent_bonus = max(0.6, self.g.rent_bonus * 0.85)
            self.announce(f"房市泡沫 租金倍率 ×{self.g.rent_bonus:.2f}")

    def voucher(self):
        with self.g.lock:
            for p in self.g.players:
                p.money += 150
            self.announce("政府發振興券 每人 +$150")

    def crash(self):
        with self.g.lock:
            for p in self.g.players:
                p.pay(max(0, p.money // 10))
            self.announce("股市崩盤 每人損失 10% 現金")

    def audit(self):
        g = self.g
        with g.lock:
            rich = max(g.players, key=lambda p: p.money)
            rich.pay(200)
        self.announce(f"國稅局查帳 {rich.pname} 補稅 $200 進公共基金")
        g.deposit_fund(200, self)   # 第三條執行緒也寫入基金


# ───────────────────────── GUI（只在主執行緒） ─────────────────────────
PLAYER_SETUP = [
    # 名稱, 顏色, 思考速度係數, 地圖, 城市
    ("玩家A", "#e53935", 1.0, MAP_TAICHUNG, "台中"),
    ("玩家B", "#1e66d0", 1.0, MAP_TAIPEI, "台北"),
]


class BoardView:
    """一位玩家專屬的地圖畫布。"""

    def __init__(self, app, parent, pid):
        self.app = app
        self.pid = pid
        name, color, _, tiles, city = PLAYER_SETUP[pid]
        self.color = color
        self.tiles = tiles
        size = GRID * CELL
        frame = tk.Frame(parent, bg=color, padx=3, pady=3)
        self.frame = frame
        tk.Label(frame, text=f"{name} 的地圖：{city}", bg=color, fg="white",
                 font=app.f(13, True)).pack(fill="x")
        self.c = tk.Canvas(frame, width=size, height=size, bg="#f7f3e8", highlightthickness=0)
        self.c.pack()

    def draw_static(self):
        c, f = self.c, self.app.f
        c.delete("all")
        for i, tile in enumerate(self.tiles):
            col, row = cell_xy(i)
            x0, y0 = col * CELL, row * CELL
            c.create_rectangle(x0 + 2, y0 + 2, x0 + CELL - 2, y0 + CELL - 2,
                               fill=TILE_COLORS[tile["type"]], outline="#999")
            c.create_text(x0 + CELL / 2, y0 + 15, text=tile["name"], font=f(8, True),
                          width=CELL - 6)
            if tile["type"] == "prop":
                c.create_text(x0 + CELL / 2, y0 + 32, text=f"${tile['price']}",
                              font=f(8), fill="#555")
            c.create_text(x0 + 9, y0 + CELL - 9, text=str(i), font=f(7), fill="#aaa")

    def draw_die(self, x, y, s, v):
        c = self.c
        c.create_rectangle(x, y, x + s, y + s, fill="white", outline=self.color, width=2, tags="dyn")
        pips = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)],
                4: [(0, 0), (0, 2), (2, 0), (2, 2)], 5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
                6: [(0, 0), (0, 1), (0, 2), (2, 0), (2, 1), (2, 2)]}[v]
        r = s / 10
        for px, py in pips:
            cx, cy = x + s * (0.22 + 0.28 * px), y + s * (0.22 + 0.28 * py)
            c.create_oval(cx - r, cy - r, cx + r, cy + r, fill=self.color, outline="", tags="dyn")

    def refresh(self, p, g, started):
        c, f = self.c, self.app.f
        c.delete("dyn")
        # 地產
        for i in range(N_TILES):
            if p.owned[i]:
                col, row = cell_xy(i)
                x0, y0 = col * CELL, row * CELL
                c.create_rectangle(x0 + 4, y0 + 4, x0 + CELL - 4, y0 + CELL - 4,
                                   outline=self.color, width=4, tags="dyn")
                c.create_text(x0 + CELL / 2, y0 + 47,
                              text=f"房子 {p.level[i]}" if p.level[i] else "已購",
                              font=f(8, True), fill=self.color, tags="dyn")
        # 棋子
        col, row = cell_xy(p.pos)
        cx, cy = col * CELL + CELL / 2, row * CELL + CELL - 17
        c.create_oval(cx - 13, cy - 13, cx + 13, cy + 13, fill=self.color, outline="white",
                      width=2, tags="dyn")
        c.create_text(cx, cy, text=p.pname[-1], fill="white", font=f(11, True), tags="dyn")

        # 中央資訊區
        left = CELL + 14
        top = CELL + 10
        alive = "存活 ✅" if p.is_alive() else ("未啟動" if not started else "已結束 ⛔")
        c.create_text(left, top, anchor="nw", font=f(9), fill="#555", tags="dyn",
                      text=f"{p.name}（{alive}）\nident = {p.ident}")
        self.draw_die(left, top + 44, 46, p.dice[0])
        self.draw_die(left + 54, top + 44, 46, p.dice[1])
        c.create_text(left + 116, top + 46, anchor="nw", text=f"${p.money}",
                      font=f(18, True), fill="#333", tags="dyn")
        c.create_text(left + 116, top + 78, anchor="nw", font=f(9), fill="#666", tags="dyn",
                      text=f"目標 ${g.target_money}")
        props = sum(p.owned)
        houses = sum(p.level)
        c.create_text(left, top + 102, anchor="nw", font=f(10), fill="#333", tags="dyn",
                      text=(f"圈數 {p.laps}/{g.target_laps}　回合 {p.turns}　等鎖 {p.wait_count} 次\n"
                            f"地產 {props} 塊　房子 {houses} 棟"))
        c.create_text(left, top + 146, anchor="nw", font=f(10, True), fill=self.color, tags="dyn",
                      text=f"狀態：{p.state}", width=GRID * CELL - 2 * CELL - 24)
        c.create_text(left, top + 174, anchor="nw", font=f(8), fill="#555", tags="dyn",
                      text="\n".join(f"• {m}" for m in list(p.recent)[-4:]),
                      width=GRID * CELL - 2 * CELL - 24)

        # 結果
        if g.winner:
            mid = GRID * CELL / 2
            win = g.winner is p
            c.create_rectangle(mid - 120, mid - 30, mid + 120, mid + 30,
                               fill="#fff8dc" if win else "#eeeeee",
                               outline="#b8860b" if win else "#999", width=3, tags="dyn")
            c.create_text(mid, mid, text="🏆 獲勝！" if win else "落敗", font=f(18, True),
                          fill="#b8860b" if win else "#777", tags="dyn")


class App:
    def __init__(self, root):
        self.root = root
        root.title("多執行緒大富翁 Multi-Thread Monopoly")
        self.font_name = self.pick_font()
        self.f = lambda size, bold=False: (self.font_name, size, "bold" if bold else "normal")
        self.log_q = queue.Queue()
        self.game = None
        self.started = False
        self.winner_shown = False
        self.build_ui()
        self.new_game()
        root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.refresh()

    def pick_font(self):
        fams = set(tkfont.families())
        for name in ("Microsoft JhengHei", "微軟正黑體", "PingFang TC", "Heiti TC",
                     "Noto Sans CJK TC", "Noto Sans TC", "WenQuanYi Micro Hei"):
            if name in fams:
                return name
        return "TkDefaultFont"

    # ---- 版面：上排兩張獨立地圖，下排控制 / 共享資源 / 紀錄 ----
    def build_ui(self):
        top = tk.Frame(self.root)
        top.pack(padx=10, pady=(10, 4))
        self.boards = [BoardView(self, top, 0), BoardView(self, top, 1)]
        self.boards[0].frame.pack(side="left", padx=(0, 8))
        mid = tk.Frame(top, width=60)
        mid.pack(side="left", fill="y")
        tk.Label(mid, text="VS", font=self.f(20, True), fg="#888").pack(expand=True)
        self.boards[1].frame.pack(side="left", padx=(8, 0))

        bottom = tk.Frame(self.root)
        bottom.pack(fill="both", expand=True, padx=10, pady=(4, 10))

        # 控制區
        ctl = ttk.LabelFrame(bottom, text="控制（主執行緒）")
        ctl.pack(side="left", fill="y")
        self.btn_start = ttk.Button(ctl, text="▶ 開始", command=self.start)
        self.btn_pause = ttk.Button(ctl, text="⏸ 暫停", command=self.toggle_pause, state="disabled")
        self.btn_reset = ttk.Button(ctl, text="⟲ 重新開始", command=self.new_game)
        self.btn_start.grid(row=0, column=0, padx=4, pady=4)
        self.btn_pause.grid(row=0, column=1, padx=4, pady=4)
        self.btn_reset.grid(row=0, column=2, padx=4, pady=4)

        ttk.Label(ctl, text="速度").grid(row=1, column=0, sticky="e")
        self.speed = tk.DoubleVar(value=1.0)
        ttk.Scale(ctl, from_=0.5, to=5.0, variable=self.speed,
                  command=lambda v: self.game and setattr(self.game, "speed", float(v))
                  ).grid(row=1, column=1, columnspan=2, sticky="we", padx=4)
        ttk.Label(ctl, text="目標現金 $").grid(row=2, column=0, sticky="e")
        self.target_money = tk.IntVar(value=2500)
        ttk.Spinbox(ctl, from_=2000, to=20000, increment=500, width=8,
                    textvariable=self.target_money).grid(row=2, column=1, sticky="w", padx=4)
        ttk.Label(ctl, text="或繞完圈數").grid(row=3, column=0, sticky="e")
        self.target_laps = tk.IntVar(value=10)
        ttk.Spinbox(ctl, from_=1, to=30, width=8,
                    textvariable=self.target_laps).grid(row=3, column=1, sticky="w", padx=4)
        ttk.Label(ctl, text="（按開始時生效）", foreground="#888").grid(row=2, column=2, rowspan=2)
        self.use_lock = tk.BooleanVar(value=True)
        ttk.Checkbutton(ctl, text="使用 Lock 保護公共基金\n（取消勾選可示範競爭條件）",
                        variable=self.use_lock,
                        command=lambda: self.game and setattr(self.game, "use_fund_lock",
                                                              self.use_lock.get())
                        ).grid(row=4, column=0, columnspan=3, sticky="w", padx=4, pady=4)

        # 共享資源
        share = tk.LabelFrame(bottom, text=" 共享資源 / Thread-劇情 ", fg="#2e7d32",
                              font=self.f(10, True))
        share.pack(side="left", fill="y", padx=8)
        self.lbl_story = tk.Label(share, justify="left", anchor="nw", font=self.f(9), width=40)
        self.lbl_story.pack(fill="x", padx=6, pady=2)
        self.lbl_fund = tk.Label(share, justify="left", anchor="w", font=self.f(10, True))
        self.lbl_fund.pack(fill="x", padx=6, pady=(4, 4))

        # 紀錄
        logf = ttk.LabelFrame(bottom, text="事件紀錄（[時間] 執行緒 → 訊息）")
        logf.pack(side="left", fill="both", expand=True)
        self.log = tk.Text(logf, height=9, width=50, font=self.f(9), state="disabled", wrap="word")
        sb = ttk.Scrollbar(logf, command=self.log.yview)
        self.log.configure(yscrollcommand=sb.set)
        self.log.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        for pid, setup in enumerate(PLAYER_SETUP):
            self.log.tag_configure(f"p{pid}", foreground=setup[1])
        self.log.tag_configure("story", foreground="#2e7d32", font=self.f(9, True))
        self.log.tag_configure("win", foreground="#b8860b", font=self.f(10, True))
        self.log.tag_configure("sys", foreground="#666")

    # ---- 遊戲控制 ----
    def new_game(self):
        if self.game:
            self.game.stop.set()
            self.game.pause.set()
            for t in self.game.players + [self.game.story]:
                if t.is_alive():
                    t.join(timeout=1.0)
        while not self.log_q.empty():
            self.log_q.get_nowait()
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")

        g = Game(self.target_money.get(), self.target_laps.get(), self.log_q)
        g.speed = self.speed.get()
        g.use_fund_lock = self.use_lock.get()
        g.players = [PlayerThread(g, pid, n, c, think, tiles, city)
                     for pid, (n, c, think, tiles, city) in enumerate(PLAYER_SETUP)]
        g.story = StoryThread(g)
        self.game = g
        self.started = False
        self.winner_shown = False
        self.btn_start.configure(state="normal")
        self.btn_pause.configure(state="disabled", text="⏸ 暫停")
        for b in self.boards:
            b.draw_static()
        self.append_log(("--:--:--", "MainThread", "新遊戲準備好了，按「開始」啟動 3 條執行緒", "sys"))

    def start(self):
        if self.started:
            return
        g = self.game
        try:
            g.target_money = int(self.target_money.get())
            g.target_laps = int(self.target_laps.get())
        except (tk.TclError, ValueError):
            pass
        self.started = True
        for t in g.players:
            t.start()
        g.story.start()
        self.btn_start.configure(state="disabled")
        self.btn_pause.configure(state="normal")

    def toggle_pause(self):
        g = self.game
        now = time.strftime("%H:%M:%S")
        if g.pause.is_set():
            g.pause.clear()
            self.btn_pause.configure(text="▶ 繼續")
            self.append_log((now, "MainThread", "暫停：pause Event 已 clear()", "sys"))
        else:
            g.pause.set()
            self.btn_pause.configure(text="⏸ 暫停")
            self.append_log((now, "MainThread", "繼續：pause Event 已 set()", "sys"))

    def on_close(self):
        if self.game:
            self.game.stop.set()
            self.game.pause.set()
        self.root.destroy()

    # ---- 每 50ms 重畫 ----
    def refresh(self):
        g = self.game
        for b, p in zip(self.boards, g.players):
            b.refresh(p, g, self.started)

        s = g.story
        self.lbl_story.configure(text=(
            f"{s.name}：{s.state}\n"
            f"已觸發 {s.count} 次劇情，等鎖 {s.wait_count} 次\n"
            f"最新劇情：{g.last_global_event}\n"
            f"租金倍率 ×{g.rent_bonus:.2f}\n"
            f"threading.active_count() = {threading.active_count()}\n"
            f"基金鎖：{'開啟 🔒' if g.use_fund_lock else '關閉 ⚠️（競爭條件中）'}"))
        lost = max(0, g.fund_expected - g.fund)
        self.lbl_fund.configure(
            text=f"公共基金（兩張地圖共用）\n實際 ${g.fund}　應有 ${g.fund_expected}　遺失 ${lost}",
            fg="#c62828" if lost > 0 else "#1565c0")

        try:
            for _ in range(50):
                self.append_log(self.log_q.get_nowait())
        except queue.Empty:
            pass

        if g.winner and not self.winner_shown:
            self.winner_shown = True
            self.btn_pause.configure(state="disabled")
            self.root.after(300, lambda w=g.winner, r=g.win_reason:
                            messagebox.showinfo("遊戲結束", f"🏆 {w.pname} 獲勝！\n{r}"))

        self.root.after(50, self.refresh)

    def append_log(self, item):
        ts, tname, msg, tag = item
        self.log.configure(state="normal")
        self.log.insert("end", f"[{ts}] {tname} → {msg}\n", tag or "sys")
        if int(self.log.index("end-1c").split(".")[0]) > 600:
            self.log.delete("1.0", "100.0")
        self.log.see("end")
        self.log.configure(state="disabled")


def main():
    if sys.platform.startswith("win"):
        try:
            from ctypes import windll
            windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
