def load_data(file_path):
    data = {}
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            name, values = line.split(":")
            arr = list(map(int, values.split(",")))
            data[name] = arr
    return data


def find_pattern_in_array(arr, pattern):
    n, m = len(arr), len(pattern)
    results = []
    for i in range(n - m + 1):
        if arr[i:i+m] == pattern:
            results.append(i)
    return results


def interactive_query(data):
    print("=== 序列查询系统已启动 ===")
    print("输入格式：20,13,83 (用逗号分隔)")
    print("输入 exit 可离开\n")

    while True:
        user_input = input("请输入要查询的数字序列： ")

        if user_input.lower() == "exit":
            print("系统结束，再见！")
            break

        try:
            pattern = list(map(int, user_input.split(",")))
        except:
            print("输入错误，请重新输入！")
            continue

        print("\n--- 查询结果 ---")
        found_any = False
        
        for name, arr in data.items():
            positions = find_pattern_in_array(arr, pattern)
            if positions:
                found_any = True
                print(f"{name} 发现 {len(positions)} 次，位置：{positions}")

        if not found_any:
            print("❌ 所有序列中都没有找到。")

        print("----------------\n")


# --------------------------
# 主程序
# --------------------------
if __name__ == "__main__":
    data = load_data("t2.txt")
    interactive_query(data)

