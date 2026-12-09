a=int(input("請輸入星星大小"))
j=0
for i in range(a,0,-1):
    for o in range(i):
        if j<a:
            for z in range(j): 
                print(' ',end='')
    for c in range(i):
        print('*',end='')
    j=j+1 
    print()
    #print(' ',end='')
    
