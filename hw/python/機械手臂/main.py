from pyniryo import *
import time

# =========================
# 1️⃣ 連線與初始化
# =========================
robot = NiryoRobot("192.168.0.4")

robot.calibrate_auto()      # 自動校正
robot.update_tool()         # 更新夾爪狀態
robot.move_to_home_pose()   # 回 Home

# =========================
# 2️⃣ 安全範圍檢查（修正版）
# =========================
def check_x(x: float):
    if not (0.2 <= x <= 0.4):
        raise ValueError(f"x超出範圍: {x}")
    return x

def check_y(y: float):
    if not (-0.3 <= y <= 0.3):
        raise ValueError(f"y超出範圍: {y}")
    return y

def check_z(z: float):
    if not (0.1 <= z <= 0.35):
        raise ValueError(f"z超出範圍: {z}")
    return z


# =========================
# 3️⃣ 定義抓取點 & 放置點
# =========================
# 👉 物品位置（要抓的地方）
pick_pose = PoseObject(
    check_x(0.25),
    check_y(0.0),
    check_z(0.15),
    0.0, 1.57, 0.0
)

# 👉 放置位置（丟到哪裡）
place_pose = PoseObject(
    check_x(0.30),
    check_y(0.15),
    check_z(0.20),
    0.0, 1.57, 0.0
)


# =========================
# 4️⃣ Pick & Place 流程
# =========================
print("🔵 回到 Home")
robot.move_to_home_pose()

print("🟡 移動到抓取點上方")
robot.move_linear_pose(
    pick_pose.x, pick_pose.y, pick_pose.z + 0.05,
    0.0, 1.57, 0.0
)

print("🟡 下降到抓取點")
robot.move_linear_pose(
    pick_pose.x, pick_pose.y, pick_pose.z,
    0.0, 1.57, 0.0
)

print("🤏 執行抓取")
robot.grasp_with_tool()
time.sleep(0.5)

print("🟡 抬起物體")
robot.move_linear_pose(
    pick_pose.x, pick_pose.y, pick_pose.z + 0.10,
    0.0, 1.57, 0.0
)

print("🟣 移動到放置點上方")
robot.move_linear_pose(
    place_pose.x, place_pose.y, place_pose.z + 0.05,
    0.0, 1.57, 0.0
)

print("🟣 下降到放置點")
robot.move_linear_pose(
    place_pose.x, place_pose.y, place_pose.z,
    0.0, 1.57, 0.0
)

print("✋ 放開物體")
robot.release_with_tool()
time.sleep(0.5)

print("🟣 抬起手臂")
robot.move_linear_pose(
    place_pose.x, place_pose.y, place_pose.z + 0.10,
    0.0, 1.57, 0.0
)

# =========================
# 5️⃣ 結束
# =========================
robot.move_to_home_pose()
robot.close_connection()

print("✅ 完成 Pick & Place")
