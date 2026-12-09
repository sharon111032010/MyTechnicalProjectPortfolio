class Node:
    def __init__(self, start, end):
        # 字串中邊的起始 index
        self.start = start

        # end 可能是整數（內部節點），也可能是 list (葉節點共享)
        self.end = end

        # 子節點，key 是字元
        self.children = {}

        # suffix link
        self.link = None


class SuffixTree:
    def __init__(self, text):
        self.text = text

        self.root = Node(-1, -1)

        # Active point
        self.active_node = self.root
        self.active_edge = -1
        self.active_len = 0

        self.remaining = 0  # 要處理的後綴數

        self.leaf_end = [-1]  # 葉節點使用共同 end

        self.last_new_node = None

        self.build()

    # 計算邊長
    def edge_length(self, node):
        end = node.end[0] if isinstance(node.end, list) else node.end
        return end - node.start + 1

    # 建樹主程式
    def build(self):
        for i in range(len(self.text)):
            self.extend(i)

    # 每加入一個字元就擴展後綴樹
    def extend(self, pos):
        self.leaf_end[0] = pos
        self.remaining += 1
        self.last_new_node = None

        while self.remaining > 0:
            if self.active_len == 0:
                self.active_edge = pos

            edge_char = self.text[self.active_edge]

            # case1: 目前字元沒有對應的邊 -> 建立新葉節點
            if edge_char not in self.active_node.children:
                self.active_node.children[edge_char] = Node(pos, self.leaf_end)

                if self.last_new_node:
                    self.last_new_node.link = self.active_node
                    self.last_new_node = None

            else:
                nxt = self.active_node.children[edge_char]
                edge_len = self.edge_length(nxt)

                # 走過這條邊
                if self.active_len >= edge_len:
                    self.active_edge += edge_len
                    self.active_len -= edge_len
                    self.active_node = nxt
                    continue

                # Case2: 字元已存在於邊上，結束
                if self.text[nxt.start + self.active_len] == self.text[pos]:
                    if self.last_new_node:
                        self.last_new_node.link = self.active_node
                        self.last_new_node = None

                    self.active_len += 1
                    return

                # Case3: 分裂邊（Split）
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

    # 列出所有後綴（用來驗證）
    def get_all_suffixes(self):
        result = []

        def dfs(node, path):
            for child in node.children.values():
                end = child.end[0] if isinstance(child.end, list) else child.end
                edge_str = self.text[child.start:end + 1]
                dfs(child, path + edge_str)

            if not node.children:
                result.append(path)

        dfs(self.root, "")
        return sorted(result)


if __name__ == "__main__":
    s = "banana$"
    tree = SuffixTree(s)

    print("✓ Suffix Tree 建立完成")
    print("所有後綴：")
    for suf in tree.get_all_suffixes():
        print(suf)

