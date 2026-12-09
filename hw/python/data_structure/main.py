# 讀取迷宮結構
def read_maze(filename):
    with open(filename, 'r') as file:
        width = int(file.readline().strip())  # 讀取迷宮的寬度
        height = int(file.readline().strip())  # 讀取迷宮的高度
        maze = []  # 創建一個空的迷宮列表
        for _ in range(height):
            maze.append(file.readline().strip().split())  # 讀取每一行迷宮的數據並加入列表
    return width, height, maze  # 返回迷宮的寬度、高度和結構

# DFS 找路徑方法
def dfs(maze, start, end, paths, path=[]):
    path.append(start)  # 將當前位置加入路徑
    if start == end:  # 如果到達終點
        paths.append(path.copy())  # 將找到的路徑加入所有路徑列表
        print_maze(maze, path)  # 輸出當前的迷宮狀態
    else:
        # 定義移動方向 (右、下、左、上)
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for direction in directions:  # 對於每一個方向
            next_step = (start[0] + direction[0], start[1] + direction[1])  # 計算下一步
            if is_valid_move(maze, next_step, path):  # 如果這一步是合法的
                dfs(maze, next_step, end, paths, path)  # 繼續搜索
    path.pop()  # 回溯，從路徑中移除當前位置

# BFS 找路徑方法 (最短路徑)
from collections import deque

def bfs(maze, start, end):
    queue = deque([start])  # 使用佇列來進行廣度優先搜索
    visited = set([start])  # 記錄已經訪問過的點
    parent = {start: None}  # 用來重建路徑的字典

    # 定義移動方向 (右、下、左、上)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while queue:  # 當佇列不為空
        current = queue.popleft()  # 取出佇列的第一個元素

        if current == end:  # 如果當前位置是終點
            return reconstruct_path(parent, end)  # 重建並返回路徑

        for direction in directions:  # 對於每一個方向
            next_step = (current[0] + direction[0], current[1] + direction[1])  # 計算下一步
            if is_valid_move(maze, next_step, visited):  # 如果這一步是合法的
                queue.append(next_step)  # 加入佇列
                visited.add(next_step)  # 標記為已訪問
                parent[next_step] = current  # 記錄當前的父節點

    return None  # 如果找不到路徑

# 檢查是否可以合法移動
def is_valid_move(maze, position, visited):
    x, y = position  # 提取位置的座標
    if 0 <= x < len(maze) and 0 <= y < len(maze[0]):  # 確保位置在迷宮範圍內
        return maze[x][y] != 'X' and position not in visited  # 確保不是牆壁並且未被訪問
    return False  # 如果超出範圍或是牆壁，返回 False

# 重建路徑
def reconstruct_path(parent, end):
    path = []  # 創建空的路徑
    current = end  # 從終點開始
    while current:  # 當前位置不為空
        path.append(current)  # 將當前位置加入路徑
        current = parent[current]  # 移動到父節點
    path.reverse()  # 反轉路徑
    return path  # 返回路徑

# 輸出當前的迷宮狀態
def print_maze(maze, path):
    # 創建一個迷宮的拷貝來標示路徑
    maze_copy = [row.copy() for row in maze]
    for step in path:  # 對於路徑上的每一個步驟
        x, y = step  # 提取座標
        maze_copy[x][y] = '1'  # 將該位置標示為 '1'，表示走過的路徑
    for row in maze_copy:  # 輸出修改後的迷宮
        print(' '.join(row))  # 輸出每一行
    print()#換行排版

# 主程式
def test():
    # 讀取迷宮結構
    width, height, maze = read_maze('maze.txt')

    # 找起點與終點
    start, end = None, None
    for i in range(height):
        for j in range(width):
            if maze[i][j] == 'B':  # 如果是起點
                start = (i, j)
            elif maze[i][j] == 'E':  # 如果是終點
                end = (i, j)

    # 確認找到起點和終點
    if start is None or end is None:
        print("起點或終點不存在")
        return

    # 使用 DFS 找路徑
    paths = []  # 用來儲存所有找到的路徑
    dfs(maze, start, end, paths)  # 進行 DFS 搜索

    if not paths:  # 如果沒有找到任何路徑
        print("DFS 無法找到路徑")
    else:
        print(f"找到 {len(paths)} 條路徑：")  # 輸出找到的路徑數量
        for idx, path in enumerate(paths):
            print(f"路徑 {idx + 1}: {path}")  # 輸出每條路徑

    # 使用 BFS 找路徑 (最短路徑)
    path_bfs = bfs(maze, start, end)
    if path_bfs:
        print("BFS 最短路徑: ", path_bfs)  # 輸出最短路徑
    else:
        print("BFS 無法找到路徑")

import sys

def main():
    # 建立輸出檔案
    output_file = open('output.txt', 'w', encoding='utf-8')
    sys.stdout = output_file  # 將 print 全部導向檔案

    # 讀取迷宮結構
    width, height, maze = read_maze('maze.txt')

    # 找起點與終點
    start, end = None, None
    for i in range(height):
        for j in range(width):
            if maze[i][j] == 'B':
                start = (i, j)
            elif maze[i][j] == 'E':
                end = (i, j)

    if start is None or end is None:
        print("起點或終點不存在")
        output_file.close()
        return

    # DFS
    paths = []
    dfs(maze, start, end, paths)

    if not paths:
        print("DFS 無法找到路徑")
    else:
        print(f"找到 {len(paths)} 條路徑：")
        for idx, path in enumerate(paths):
            print(f"路徑 {idx + 1}: {path}")

    # BFS
    path_bfs = bfs(maze, start, end)
    if path_bfs:
        print("BFS 最短路徑: ", path_bfs)
    else:
        print("BFS 無法找到路徑")

    # 關閉檔案
    output_file.close()
if __name__ == "__main__":
    main()

