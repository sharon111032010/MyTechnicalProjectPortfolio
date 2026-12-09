lis=[33,5,89,2,-4,9,4,98,0,34]
def inserSort(lis):
    for i in range(len(lis)):
        a=lis[i]
        b=i-1
        while (b>=0 and lis[b]>a):
            lis[b+1]=lis[b]
            b-=1
        lis[b+1]=a
    print('小到大：',lis)
inserSort(lis)
lis=[4,5,3,7,33,4,999,0]
inserSort(lis)
