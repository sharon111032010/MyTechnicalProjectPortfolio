count = int(input("請輸入您最後購買的金額:"))
print("折扣後金額為：",end=" ")
if(count>8000):
    print(count*0.95)
elif(count>18000):
    print(count*0.9)
elif(count>28000):
    print(count*0.8)
elif(count>38000):
    print(count*0.7)


