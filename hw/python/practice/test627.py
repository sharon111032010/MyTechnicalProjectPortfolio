put=int(input("imput a number:"))
c=int(put/2)
print(c)
#if put%2==1:
for i in range(1,put+1):
    for o in range(1,put+1):
        if put%2==1 and((i<=c+1 and o<=c+1 or o==c+1 )or(i>=c+1 and o>=c+1 )):
            print("        ",end=" ")
        elif put%2==0 and((i<=c+1 and o<=c+1 or o==c or o==c+1)or i>=c and o>=c):
            print('        ',end=' ')
        else:
            print('{:2}*{:2}={:3}'.format(i,o,i*o),end=' ')
    print()
'''
else:
    for i in range(1,put+1):
        for o in range(1,put+1):
            if ((i<=c+1 and o<=c+1 or o==c or o==c+1)or i>=c and o>=c):
                print('        ',end=' ')
            else:
                print('{:2}*{:2}={:3}'.format(i,o,i*o),end=' ')
        print()
'''
