from itertools import combinations

# =====================
# 物品資料
# =====================
items = [
    (1,"桌子A",20,30,30),
    (2,"桌子B",18,28,28),
    (3,"椅子A",7,10,20),
    (4,"椅子B",6,9,18),
    (5,"書櫃A",25,35,45),
    (6,"書櫃B",22,32,42),
    (7,"沙發A",24,30,50),
    (8,"沙發B",26,33,55),
    (9,"茶几",10,12,22),
    (10,"電視櫃",15,18,35),

    (11,"電腦A",4,5,90),
    (12,"電腦B",5,6,95),
    (13,"螢幕A",5,8,70),
    (14,"螢幕B",6,9,75),
    (15,"筆電",3,4,85),
    (16,"主機",8,10,120),
    (17,"印表機",7,9,60),
    (18,"路由器",2,2,40),
    (19,"音響",6,7,65),
    (20,"投影機",9,11,80),

    (21,"咖啡機A",4,5,60),
    (22,"咖啡機B",5,6,65),
    (23,"熱水壺",2,3,30),
    (24,"冰箱小",20,25,100),
    (25,"冰箱大",28,35,140),
    (26,"電風扇",3,4,25),
    (27,"空氣清淨機",6,8,55),
    (28,"微波爐",10,12,70),
    (29,"烤箱",12,14,75),
    (30,"飲水機",8,10,65),

    (31,"遊戲機",3,4,80),
    (32,"VR設備",5,6,110),
    (33,"書桌燈",2,2,20),
    (34,"地毯",7,9,25),
    (35,"收納箱",4,5,15),
    (36,"電話",1,1,10),
    (37,"鍵盤滑鼠",2,2,50),
    (38,"檯燈B",2,3,18),
    (39,"加濕器",3,4,28),
    (40,"小裝飾",1,1,8),
]

# =====================
# 互斥規則
# =====================
conflict_pairs = {
    (1,2),
    (7,8),
    (11,12),
    (13,14),
    (21,22),
    (24,25)
}

# 電子設備（11~20）
electronics = set(range(11,21))

# =====================
# 檢查合法性
# =====================
def valid(selected):
    ids = [i[0] for i in selected]

    # 至少12個
    if len(ids) < 12:
        return False

    # 電子設備 ≤ 5
    if sum(1 for i in ids if i in electronics) > 5:
        return False

    # 重量/體積/價值
    w = sum(i[2] for i in selected)
    v = sum(i[3] for i in selected)

    if w > 60 or v > 50:
        return False

    # 互斥
    idset = set(ids)
    for a,b in conflict_pairs:
        if a in idset and b in idset:
            return False

    return True

# =====================
# 暴力搜尋
# =====================
best_value = 0
best_set = None

n = len(items)

for mask in range(1 << n):
    selected = []
    for i in range(n):
        if mask & (1 << i):
            selected.append(items[i])

    if not valid(selected):
        continue

    value = sum(i[4] for i in selected)

    if value > best_value:
        best_value = value
        best_set = selected

# =====================
# 輸出結果
# =====================
print("最佳價值:", best_value)
print("選擇物品:")
for i in best_set:
    print(i)
