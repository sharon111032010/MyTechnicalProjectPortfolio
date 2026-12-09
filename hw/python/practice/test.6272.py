put=int(input("imput a number"))
s=put//2
for i in range(1,put+1):
    for o in range(1,put+1):
        if put%2==1 and (i+o<=s+1  or o-i>=s+1 or ( i>s+1  and i-o<=s and o<=s+1 ) or  i+o<=s+1+put and o>s+1 and i>s+1) :

            #print("{:2}".format('*'),end=" ")
            print('         ',end=' ')
       
        elif put%2==0 and (i+o<=s  or o-i>=s+1 or ( i>s+1  and i-o<=s and o<=s+1 ) or  i+o<=s+1+put and o>s+1 and i>s+1 or i=s+1) :

            #print("{:2}".format('*'),end=" ")
            print('         ',end=' ')
        else:
            #print("{:2}".format(i*o),end=' ')
            print('{:2}*{:2}={:3}'.format(i,o,i*o),end=' ')
    print()
 
 

