#00100 - The 3n + 1 problem
'''
1. input n
2. print n
3. if n = 1 then STOP
4. if n is odd then n ←− 3n + 1
5. else n ←− n/2
6. GOTO 2
// odd ->單數
// else ->雙數
'''
'''
input :
    兩數
    兩數
    ...
    ...
    ...
output :
    兩數 中間的幾次（經過 上方演算法後 有幾次輸出
'''

#for i in range(arr[0],arr[1]) :
# 在 i < J 的情況下
'''
def findCycle (i):
    num=1
    while (i!=1):
        if (i%2==1):
            i=3*i+1
        else :
            #python 取 // 整數 不然/可能會是float
            i=i//2
        num+=1
    return num
'''
# 用遞迴的方式去寫  43行 意思是 當前 的次數 會等於 下一次的次數 加上自己
#ex: fun(3) = 1 + fun(10)
# 3 的下一次 會是 10 => 3 * 3 + 1 = 10
# fun(10) = 7次 
# fun(3) = 1 + 7 次
memo = {1:1}
def findCycle (i):
    if i in memo :
        return memo[i]
    if (i%2==1):
        memo[i]= 1 + findCycle(3*i+1)
    else :
        memo[i]= 1 + findCycle(i//2)
    return memo[i]

'''
def findMax(j,k):
    count = []
    for i in range(j,k+1):
        count.append(findCycle(i))
    return max(count)
'''
def findMax(j,k):
    m = 0
    for i in range(j,k+1):
        m = max(m,findCycle(i))
    return m

import sys
for line in sys.stdin:
    arr = list(map(int,line.split()))
    print(arr[0],arr[1],end=" ")
    arr.sort()
    ans =findMax(arr[0],arr[1])
    print(ans)
    


