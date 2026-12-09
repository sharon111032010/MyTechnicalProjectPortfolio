def binary_search(nums, target):
    left = 0
    right = len(nums) - 1
    comparisons = 0  # 計算比較次數

    while left <= right:
        comparisons += 1  # 每次進行比較都計數
        mid = (left + right) // 2

        if nums[mid] == target:
            print(f"比較次數: {comparisons}")
            return mid
        elif nums[mid] > target:
            right = mid - 1
        else:
            left = mid + 1

    print(f"比較次數: {comparisons}")
    return -1


data = [1, 4, 5, 7, 8, 11, 13, 15, 17, 18, 21, 25, 27, 29, 33, 35, 36, 38, 41, 44, 46, 49, 51]

print(binary_search(data, 35))  # 15

