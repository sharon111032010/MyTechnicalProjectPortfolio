import random as rd
lis=[0,0,0]

while sum(lis)!=12 or (lis[0]%2!=1 and lis[1]%2!=1 and lis[2]%2!=1):
  lis[0]=rd.randint(1,6+1)
  lis[1]=rd.randint(1,6+1)
  lis[2]=rd.randint(1,6+1)
print(lis)


