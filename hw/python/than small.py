#找出最小值
lis=[3,-84,55,-4,89,38,55,38,93,-2,4,99,33,44]
a=0
b=1

for i in range(15):
    if lis[a]<lis[b]:
        b=b+1
    elif lis[a]>lis[b]:
        a=a+1
    elif lis[a]==lis[b]:
        b=b+2
if b>=13:
    b=13
if lis[a]<lis[b]:
    print(lis[a])
elif lis[a]>lis[b]:
    print(lis[b])
else:
    print(lis[a])
#不正常情況了有14個數若把負數放在lis[3]就會報錯後面就不會
