lis=[int(input("請輸入第一組x值")),int(input("請輸入第一組y值"))]
lis_2=[int(input("請輸入第二組x值")),int(input("請出輸入第二組y值"))]

a=((lis_2[1]-lis[1])/(lis_2[0]-lis[0]))
print("斜率等於"+str(a))

b=(lis[1]/(a*lis[0]))
print("y截距等於"+str(b))

print("y="+str(a)+"x+"+str(b))

