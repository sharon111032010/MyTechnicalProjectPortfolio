# -----------------------------
# Suffix Tree 節點
# -----------------------------
class Node:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self.children = {}
        self.link = None


# -----------------------------
# Suffix Tree 主程式
# -----------------------------
class SuffixTree:
    def __init__(self, arr):
        # 轉換成字串，每個數字之間用特殊分隔符 (避免多位數混淆)
        self.sep = "#"
        self.text = self.sep.join(map(str, arr)) + "$"
        self.arr = arr

        self.root = Node(-1, -1)
        self.active_node = self.root
        self.active_edge = -1
        self.active_len = 0
        self.remaining = 0
        self.leaf_end = [-1]
        self.last_new_node = None
        self.build()

    def edge_length(self, node):
        end = node.end[0] if isinstance(node.end, list) else node.end
        return end - node.start + 1

    def build(self):
        for i in range(len(self.text)):
            self.extend(i)

    def extend(self, pos):
        self.leaf_end[0] = pos
        self.remaining += 1
        self.last_new_node = None

        while self.remaining > 0:
            if self.active_len == 0:
                self.active_edge = pos

            edge_char = self.text[self.active_edge]

            if edge_char not in self.active_node.children:
                self.active_node.children[edge_char] = Node(pos, self.leaf_end)
                if self.last_new_node:
                    self.last_new_node.link = self.active_node
                    self.last_new_node = None
            else:
                nxt = self.active_node.children[edge_char]
                edge_len = self.edge_length(nxt)

                if self.active_len >= edge_len:
                    self.active_edge += edge_len
                    self.active_len -= edge_len
                    self.active_node = nxt
                    continue

                if self.text[nxt.start + self.active_len] == self.text[pos]:
                    if self.last_new_node:
                        self.last_new_node.link = self.active_node
                        self.last_new_node = None
                    self.active_len += 1
                    return

                split_end = nxt.start + self.active_len - 1
                split = Node(nxt.start, split_end)
                self.active_node.children[edge_char] = split
                split.children[self.text[pos]] = Node(pos, self.leaf_end)
                nxt.start += self.active_len
                split.children[self.text[nxt.start]] = nxt

                if self.last_new_node:
                    self.last_new_node.link = split
                self.last_new_node = split

            self.remaining -= 1
            if self.active_node == self.root and self.active_len > 0:
                self.active_len -= 1
                self.active_edge = pos - self.remaining + 1
            elif self.active_node != self.root:
                self.active_node = self.active_node.link if self.active_node.link else self.root

    # 在字串形式上搜尋 pattern
    def search(self, pattern):
        pat_str = self.sep.join(map(str, pattern))
        node = self.root
        i = 0
        while i < len(pat_str):
            c = pat_str[i]
            if c not in node.children:
                return False
            child = node.children[c]
            edge_len = self.edge_length(child)
            j = 0
            while j < edge_len and i < len(pat_str):
                if self.text[child.start + j] != pat_str[i]:
                    return False
                i += 1
                j += 1
            node = child
        return True


# -----------------------------
# 讀檔
# -----------------------------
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


# -----------------------------
# 互動查詢
# -----------------------------
def interactive_query(data):
    print("=== Suffix Tree 查詢系統 ===")
    print("輸入數列用逗號分隔，例如：1,2,3")
    print("輸入 exit 可離開\n")

    # 建立每個序列的 Suffix Tree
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
            if tree.search(pattern):
                found_any = True
                print(f"{name} ✅ 找到序列")
        if not found_any:
            print("❌ 所有序列中都沒有找到。")
        print("----------------\n")


# -----------------------------
# 主程式
# -----------------------------
if __name__ == "__main__":
    data = load_data("t2.txt")
    interactive_query(data)

