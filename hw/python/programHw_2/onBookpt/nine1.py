#99乘法表-1
for x in range(1,9+1):
    #print(f'{x:3d}',end='')
    if x==1:
        print('   ',end='')
        for i in range(1,10):
            print(f'{i:3d}',end='')
            if i==9:
                print()
    print(f'{x:3d}',end='')
    for y in range(1,9+1):
        #if x<=y:
        print(f'{x*y:3d}',end='')
    print()
#    print(x)
lst=[1,2,2,2,[1,2,[1,1,]3,3],3,]
