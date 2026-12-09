'''
這是一個菱形輸出的星星
不過好像不是正方形
'''
put=int(input("input a number:"))
for i in range(put,0,-1):
    
    for o in range(i-1):
        print(" ",end="")
    #print()
    
    for o in range((put-i+1)*2-1):
        print('*',end='')#如果在＊後面加空白會有微正方形喔
    print()
    #if i+1=put :

    
for i in range(put):
    for o in range(i+1):
        print(" ",end='')
    #print('*')
    for o in range((put-i-1)*2-1):
        print("*",end='')
    print()
'''
for i in range(put):
    for o in range(i+1):
        print('*',end='')
    print()
for i in range(put,0,-1):
    for o in range(i-1):
        print('*',end='')
    print()
'''
