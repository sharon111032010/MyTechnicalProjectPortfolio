import random as rd

#重複投擲三顆骰子直到其和為12且其中兩顆骰子為奇數為止。輸出範例：第10次擲出4, 5, 3

arr = [0,0,0] #輸出
num = 0 #數字暫存
count=0 #判斷單雙
#當和不等於 12 或是 雙入不只一個的時候 進入迴圈
while (sum(arr) != 12 or count!=1):
    count=0
    for i in range(3):
        arr[i]=rd.randint(1,6)
        if (arr[i]%2 == 0):
            count+=1
    print(arr,count)
print(arr)

    
