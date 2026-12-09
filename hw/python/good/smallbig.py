lis=[13,45,104,42,45,83,555,82,59,90,30,74,90,48,34,47,88,88,36,86]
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

print(a,end=' ')
#lis.remove(a)
print(b)
#lis.remove(b)
#print(lis)
