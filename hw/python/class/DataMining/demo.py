class Node:
    def __init__(self):
        self.children = {}
        self.suffix_index = -1


class SuffixTree:
    def __init__(self, arr, debug_build=False, debug_search=False):
        self.arr = arr
        self.root = Node()
        self.debug_build = debug_build
        self.debug_search = debug_search
        self.build()

    def build(self):
        for i in range(len(self.arr)):
            self._insert_suffix(i)

    def _insert_suffix(self, start_pos):
        node = self.root

        if self.debug_build:
            print("\n==============================")
            print(f"插入 suffix（起點 {start_pos}）：{self.arr[start_pos:]}")

        for i in range(start_pos, len(self.arr)):
            elem = self.arr[i]

            if self.debug_build:
                print(f"  目前 children：{list(node.children.keys())}")
                print(f"  走元素：{elem}")

            if elem not in node.children:
                leaf = Node()
                leaf.suffix_index = start_pos
                node.children[elem] = leaf

                if self.debug_build:
                    print("  ➜ 建立新節點")
            else:
                if self.debug_build:
                    print("  ➜ 使用既有節點")

            node = node.children[elem]

    # ===== 搜尋（含流程 + 最後總結）=====
    def search(self, pattern):
        node = self.root

        if self.debug_search:
            print("\n------------------------------")
            print(f"開始搜尋：{pattern}")

        for elem in pattern:
            if self.debug_search:
                print(f"  目前 children：{list(node.children.keys())}")
                print(f"  比對元素：{elem}")

            if elem not in node.children:
                if self.debug_search:
                    print("  ❌ 中斷（找不到）")
                return []

            if self.debug_search:
                print("  ✅ 繼續往下")

            node = node.children[elem]

        result = []
        self._collect_suffixes(node, result)
        result = sorted(set(result))

        if self.debug_search:
            print(f"  ✔ 此序列找到位置：{result}")

        return result

    def _collect_suffixes(self, node, result):
        if node.suffix_index != -1:
            result.append(node.suffix_index)
        for child in node.children.values():
            self._collect_suffixes(child, result)


# ===== 檔案讀取 =====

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


# ===== 互動查詢 =====

def interactive_query(data):
    print("=== Suffix Tree 查詢系統 ===")
    print("輸入數列（例：1,2,3），exit 離開\n")

    trees = {
        name: SuffixTree(arr, debug_build=False, debug_search=True)
        for name, arr in data.items()
    }

    while True:
        user_input = input("查詢：")
        if user_input.lower() == "exit":
            break

        try:
            pattern = list(map(int, user_input.split(",")))
        except:
            print("格式錯誤\n")
            continue

        summary = {}  # ⭐ 最終總結用

        for name, tree in trees.items():
            print(f"\n【序列 {name}】")
            positions = tree.search(pattern)
            if positions:
                summary[name] = positions

        # ===== 最後再次顯示「找到哪些」=====
        print("\n========== 查詢總結 ==========")
        if summary:
            for name, positions in summary.items():
                print(f"{name} ✅ 出現位置：{positions}")
        else:
            print("❌ 所有序列皆未找到")
        print("==============================\n")


if __name__ == "__main__":
    data = load_data("t2.txt")
    interactive_query(data)

