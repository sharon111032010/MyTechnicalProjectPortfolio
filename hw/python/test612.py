lis=[]
o=0
for i in range(123,987+1):
    o=str(i)
    if (int(o[0])+int(o[1])+int(o[2]))%2==1 and o[0]!=o[1]!=o[2] :
        lis.append(int(o[0])+int(o[1])+int(o[2]))
        print(int(o[0])+int(o[1])+int(o[2]))
print(lis)
print(len(lis))
lis.sort()
print(lis)      
