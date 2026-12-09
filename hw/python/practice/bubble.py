lis=[34,56,36,8,-3,0,45,-3,-5,33,25,0,33]
def buble(lis):
    iTmp=0
    length=len(lis)
    for o in range(length-1):
        for i in range(len(lis)-1):
            if(lis[i]>lis[i+1]):
                tmp=lis[i]
                lis[i]=lis[i+1]
                lis[i+1]=tmp
    print("從小到大：",lis)
buble(lis)
lis=[23,45,66,345]
buble(lis)
pri

        

