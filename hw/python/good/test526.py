put=int(input("input a number:"))
#if put%2==0:
for i in range(1,put+1):
    for o in range(1,put+1):
        if put%2==1:
            if  ((i<=put//2+1 and o<=put//2+1) or i==put//2+1)or(i>=put//2+1 and o>=put//2+1):
                print("       ",end=' ')
            else:
                print("{:-2}*{:2}={:-3d}".format(i,o,i*o),end=" ")
        elif put%2==0:
            if  i==5 or i==6 or (i<=5 and o<=6) or i>=5 and o>=6 : 
                print("       ",end=' ')
            else:
                print("{:-2}*{:2}={:-3d}".format(i,o,i*o),end=" ")
    print()
'''
else:
    for i in range(1,put+1):
        for o in range(1,put+1):
            if  i==o or i+o==put+1 or i==(put//2+1) or o==(put//2+1):
                print("       ",end=' ')
            else:
                print("{}*{:2}={:-3d}".format(o,i,i*o),end=" ")
        print()
        
            if  i==o or i+o==put+1 or i==(put//2)or i==(put//2+1) or o==(put//2) or o==(put//2+1):

            if  i==o or i+o==put+1 or i==(put//2+1) or o==(put//2+1):
'''
