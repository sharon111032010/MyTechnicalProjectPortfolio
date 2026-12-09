class Node:
    def __init__(self):
        self.children = {}
        self.link = None
        self.start = -1
        self.end = -1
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
            print("從 root 開始")

        for i in range(start_pos, len(self.arr)):
            elem = self.arr[i]

            if self.debug_build:
                print(f"\n  目前節點 children：{list(node.children.keys())}")
                print(f"  下一步元素：{elem}")

            if elem not in node.children:
                leaf = Node()
                leaf.suffix_index = start_pos
                node.children[elem] = leaf

                if self.debug_build:
                    print(f"  ➜ 建立新節點（leaf），suffix_index = {start_pos}")
            else:
                if self.debug_build:
                    print("  ➜ 使用既有節點")

            node = node.children[elem]

    # ===== 搜尋（含過程輸出） =====
    def search(self, pattern):
        node = self.root

        if self.debug_search:
            print("\n==============================")
            print(f"開始搜尋 pattern：{pattern}")
            print("從 root 開始")

        for elem in pattern:
            if self.debug_search:
                print(f"\n  目前節點 children：{list(node.children.keys())}")
                print(f"  嘗試比對元素：{elem}")

            if elem not in node.children:
                if self.debug_search:
                    print("  ❌ 找不到，搜尋中斷")
                return []

            if self.debug_search:
                print("  ✅ 成功往下")

            node = node.children[elem]

        result = []
        self._collect_suffixes(node, result)
        result = sorted(set(result))

        if self.debug_search:
            print(f"\n搜尋完成，命中位置：{result}")

        return result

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
    print("=== Suffix Tree 查詢系統（含建樹與搜尋過程） ===")
    print("輸入數列用逗號分隔，例如：1,2,3")
    print("輸入 exit 可離開\n")

    print("正在建立 Suffix Tree（顯示建樹過程）...")
    trees = {}

    for name, arr in data.items():
        print(f"\n######## 建立序列：{name} ########")
        trees[name] = SuffixTree(
            arr,
            debug_build=True,
            debug_search=True
        )

    print("\n建樹完成 ✅\n")

    while True:
        user_input = input("請輸入要查詢的數列：")
        if user_input.lower() == "exit":
            print("系統結束")
            break

        try:
            pattern = list(map(int, user_input.split(",")))
        except:
            print("輸入格式錯誤")
            continue

        found_any = False
        for name, tree in trees.items():
            print(f"\n====== 在序列 {name} 中搜尋 ======")
            positions = tree.search(pattern)
            if positions:
                found_any = True
                print(f"{name} ✅ 出現位置：{positions}")

        if not found_any:
            print("\n❌ 所有序列中都沒有找到")

        print("\n----------------\n")


if __name__ == "__main__":
    data = load_data("t2.txt")
    interactive_query(data)

