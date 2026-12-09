lis=[13,45,104,42,45,83,555,82,59,90,30,74,90,48,34,47,88,88,86]
a=lis[0]

b=lis[0]
if len(lis)%2==1:
    y=len(lis)//2+1
else :
    y=len(lis)//2
for g in range(y):

    print(g+1,end=' ')
    a=lis[0]
    b=lis[0]
    for i in range(len(lis)):
        if a>=lis[i]:
            a=lis[i]
        else :
            a=a
        if  b>=lis[i]:
            b=b
        else :
            b=lis[i]
    if a==b:
        print('small=big:',a)
        lis.remove(a)
    else:
        print('small:',a,end=' ')
        lis.remove(a)
        print('big:',b)
        lis.remove(b)
        print(lis)
'''
else:  
    for g in range( len(lis)//2):
        print(g+1,end=' ')
        a=lis[0]
        b=lis[0]
        for i in range(len(lis)):
            if a>=lis[i]:
                a=lis[i]
            else :
                a=a
            if  b>=lis[i]:
                b=b
            else :
                b=lis[i]
        print('small:',a,end=' ')
        lis.remove(a)
        print('big:',b)
        lis.remove(b)
        print(lis)
    
'''
    
    
#print(a)
