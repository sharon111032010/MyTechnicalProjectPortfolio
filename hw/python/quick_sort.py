def quick_sort(arr, low, high):
    if low < high:
        # 進行劃分，並得到基準點的索引
        pi = partition(arr, low, high)
        #print(f"Array after partitioning: {arr}")  # 顯示劃分後的陣列
        quick_sort(arr, low, pi - 1)  # 針對左半部分進行快速排序
        quick_sort(arr, pi + 1, high)  # 針對右半部分進行快速排序

def partition(arr, low, high):
    pivot = arr[high]  # 選擇最右邊的元素作為基準
    i = low - 1  # 設定較小元素的索引
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  # 交換元素
            print(f"Array after swapping: {arr}")  # 顯示交換後的陣列
    arr[i + 1], arr[high] = arr[high], arr[i + 1]  # 將基準元素交換到正確的位置
    print(f"Array after final pivot swap: {arr}")  # 顯示最終的交換結果
    return i + 1  # 返回基準元素的索引

arr = [34, 56, 12, 79, 45, 99, 2, 16]
i=[2, 12, 16, 34, 45, 56, 79, 99]
arr= [99,79,56,45,34,16,12,2]
arr=[5,5,5,5,5,5,5,5]
print("Initial array:", arr)
quick_sort(arr, 0, len(arr) - 1)
print("Sorted array:", arr)

