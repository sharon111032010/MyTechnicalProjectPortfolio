lis=[23,45,55,-4,56,88,9,-3,9,0,-3]
def selection(lis):
    max_1=lis[0]
    #min_1=lis[1]
    length=len(lis)
    for o in range(length,0,-1):
        #print(o)
        #print("max:",max_1)
        for i in range(0,o):
            #print(i)
            if(max_1<lis[i]):
                max_1=lis[i] 
                #print(max_1)
        #print(max_1)
        lis.remove(max_1)
        lis.append(max_1)
        #print(lis)
        max_1=lis[0]
    print("大到小：",lis)
selection(lis)
lis=[3,4,66,44,67,34,0]
selection(lis)
