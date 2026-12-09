#99乘法表-3
for x in range(1,10):
    if x==1:
        print('   ',end='')
        for i in range(1,10):
            print(f'{i:3d}',end="")
            if i==9:
                print()
    print(f'{x:3d}',end='')
    for y in range(1,10):
        if 3<=x<=7 and 3<=y<=7:
            print('   ',end='')
        else:
            print(f'{x*y:3d}',end='')
    print()
