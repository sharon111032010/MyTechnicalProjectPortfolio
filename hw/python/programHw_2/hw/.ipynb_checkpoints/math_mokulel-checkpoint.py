def factors(n):
    lis=[]
    for i in n :
        if n%i == 0 :
            print(i)
            lit.append(i)
    return lis
    #pass

def isprime(x):
    a=0
    for i in range(1,x):
        if  x%i==0 :
            a+=1
            #print(i)
    if a==1 :
        return True
    else :
        return False
def primes(n):
    lis=[]
    for i in range(x+1):
        if isprime(i):
            lis.append(i)
    return lis
