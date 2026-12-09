first=int(1)
last=int(1)
for i in range(81):
    #    print(str(first)+"*"+str(last))
    print(f"  {first}*{last}= %2d" %(first * last), end="")
    last=last+1
    if last%9==1:
        first=first+1
        last=last-9

