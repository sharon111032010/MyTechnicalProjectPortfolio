def factors(n):
    lis=[]
    for i in range(1,n):
        if n%i == 0 :
            #print(i)
            lis.append(i)
    return lis

