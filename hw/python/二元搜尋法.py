'''
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    comparisons = 0  # 計算比較次數

    while left <= right:
        comparisons += 1  # 每次比較都計數
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid, comparisons  # 找到目標，返回索引和比較次數
        elif arr[mid] < target:
            left = mid + 1  # 移動到右半邊
        else:
            right = mid - 1  # 移動到左半邊

    return -1, comparisons  # 若未找到，返回 -1 和比較次數


# 測試數列和目標
arr = [1, 4, 5, 7, 8, 11, 13, 15, 17, 18, 21, 25, 27, 29, 33, 35, 36, 38, 41, 44, 46, 49, 51]
target = 35

# 執行搜尋
index, comparisons = binary_search(arr, target)

# 輸出結果
if index != -1:
    print(f"目標數字 {target} 在索引 {index}，比較次數為 {comparisons} 次。")
else:
    print(f"目標數字 {target} 不在數列中，進行了 {comparisons} 次比較。")

'''

def binary_search(nums, target):
    left = 0
    count=0
    right = len(nums) - 1

    while left <= right:
        count+=1
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            right = mid - 1
        else:
            left = mid + 1

    print(count)
    return -1


arr = [1, 4, 5, 7, 8, 11, 13, 15, 17, 18, 21, 25, 27, 29, 33, 35, 36, 38, 41, 44, 46, 49, 51]
data = [1, 2, 3, 4, 5, 16, 32, 73, 85, 97]

print(binary_search(arr,35))  # 7
print(binary_search(data, 3))  # 2
print(binary_search(data, 7))  # -1



