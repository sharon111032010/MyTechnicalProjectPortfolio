#10079Pizza Cutting
'''
一個圓面積去作切蛋糕的動作
能切出最多塊為原則 作爲輸出
'''
a = 0 
while (1):
    a = int(input())
    if(a<0):
        break;
    print(int(((a*(a+1))//2)+1))
'''
def fun (b):
    a = int(b)
    if (a == 0):
        return 1
    if (a == 1):
        return 2
    b=((a*(a+1))//2)+1
    return b
a = 0 
while (1):
    a = input()
    if(int(a)<0):
        break;
    print(int(fun(a)))
'''