put=int(input("input a number:"))
for i in range(1,put+1):
    for o in range(1,put+1):
        
        if ((i<=put//2+1 and o<=put//2+1) or i==put//2+1)or(i>=put//2+1 and o>=put//2+1):
            print("       ",end=" ")
        else:
            print("{:-2}*{:2}={:-3}".format(i,o,i*o),end=' ')
    print()


        if ((i<=put//2+1 and o<=put//2+1) or i==put//2+1)or(i>=put//2+1 and o>=put//2+1):
            
