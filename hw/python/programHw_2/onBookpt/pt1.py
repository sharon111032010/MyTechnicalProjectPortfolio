#練習半個棱形
ip=int(input('please input a number:'))
for x in range(ip,0,-1):
    for o in range(x,0,-1):
        print(' ',end=' ')
    for y in range(ip,x,-1):
        print('*',end=' ')
    print()
for x in range(ip,0,-1):
    for o in range(ip,x,-1):
        print(' ',end=' ')
    for y in range(x,0,-1):
        print('*',end=' ')
    print()
