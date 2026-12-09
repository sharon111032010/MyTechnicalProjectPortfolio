class Node:
    def __init__(self):
        self.children = {}     # key = 整數元素
        self.link = None
        self.start = -1        # 對內部節點保留
        self.end = -1          # 對內部節點保留
        self.suffix_index = -1 # 葉子節點用來記錄 suffix 起點


class SuffixTree:
    def __init__(self, arr):
        self.arr = arr
        self.root = Node()
        self.build()

    def build(self):
        # 建立所有後綴
        for i in range(len(self.arr)):
            self._insert_suffix(i)

    def _insert_suffix(self, start_pos):
        node = self.root
        # 從 start_pos 開始建立後綴
        for i in range(start_pos, len(self.arr)):
            elem = self.arr[i]
            if elem not in node.children:
                leaf = Node()
                leaf.suffix_index = start_pos
                node.children[elem] = leaf
            node = node.children[elem]

    # 搜尋 pattern，回傳所有出現起始位置
    def search(self, pattern):
        node = self.root
        for elem in pattern:
            if elem not in node.children:
                return []
            node = node.children[elem]

        # 收集所有子葉子的 suffix_index
        result = []
        self._collect_suffixes(node, result)
        return sorted(set(result))

    def _collect_suffixes(self, node, result):
        if node.suffix_index != -1:
            result.append(node.suffix_index)
        for child in node.children.values():
            self._collect_suffixes(child, result)


# ======= File loading + interactive =======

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


def interactive_query(data):
    print("=== Suffix Tree 查詢系統（完整元素單位） ===")
    print("輸入數列用逗號分隔，例如：1,2,3")
    print("輸入 exit 可離開\n")

    print("正在建立 Suffix Tree ...")
    trees = {name: SuffixTree(arr) for name, arr in data.items()}
    print("完成 ✅\n")

    while True:
        user_input = input("請輸入要查詢的數列：")
        if user_input.lower() == "exit":
            print("系統結束，再見！")
            break
        try:
            pattern = list(map(int, user_input.split(",")))
        except:
            print("輸入錯誤，請重新輸入！")
            continue

        found_any = False
        for name, tree in trees.items():
            positions = tree.search(pattern)
            if positions:
                found_any = True
                print(f"{name} ✅ 出現位置：{positions}")
        if not found_any:
            print("❌ 所有序列中都沒有找到。")
        print("----------------\n")


if __name__ == "__main__":
    data = load_data("t2.txt")
    interactive_query(data)

