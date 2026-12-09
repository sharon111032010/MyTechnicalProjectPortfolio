list_1=[104,24,10,34,104,33, -123, 122, 104,34,75,87,34,768,37,8,9]#目前有九個數
g=len(list_1)
for c in range(1,g+1):
    print(c,end=' ')    
    b=0
    a=0
    #for i in range(c-1):
    while b!=(len(list_1)-1) and a!=(len(list_1)-1): 
        if list_1[b]>list_1[a]:
            if a>b:
                a=a+1
            elif b>a:
                a=b+1
        elif list_1[b]<list_1[a] :
            if a>b:
                b=a+1
            elif b>a:
                b=b+1
        elif list_1[b]==list_1[a]:
                a=a+1
    if list_1[a]>list_1[b]:
        print(list_1[a])
        del list_1[a]
    elif list_1[a]<list_1[b]:
        print(list_1[b])
        del list_1[b]
    else:
        print(list_1[a])
        del list_1[a]
#print(list_1[0])
