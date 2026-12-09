put=int(input("input a number:"))
for i in range(1,put+1):
    for o in range(1,put+1):
        print(o,"*",i,"=",i*o,end=' ')
    print()
