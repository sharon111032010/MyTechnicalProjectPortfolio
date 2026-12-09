lis=[18,14,24,55,78]
a=1
b=0
for i in range(6):
    while lis[b]>lis[a]:
        b=b+2
    while lis[b]<lis[a]:
        a=a+1
    while lis[b]==lis[a]:
        b=b-1
    print(a,"a",lis[a])
    print(b,"b",lis[b])

    

    
