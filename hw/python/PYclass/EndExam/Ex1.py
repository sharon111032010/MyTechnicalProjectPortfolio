#%% 第一題
a = int(input ("請輸入第一個數:"))
b = int(input ("請輸入第二個數:"))
if (a>b):
    print("當然是",a,">",b,"第一個數比較大\n這算什麼問題")
elif(b>a):
    print("當然是",b,">",a,"第二個數比較大\n這算什麼問題")
else:
    print("輸入錯誤")
#%% 第二題
def calculate_bmi(weight, height):
    bmi = weight / ((height/100) ** 2)
    return bmi

height =float(input("請輸入您的身高: "))
weight =float(input("請輸入您的體重: "))
bmi = calculate_bmi(weight, height)
print("身高: {:.0f} 公分".format(height))
print("體重: {:.0f} 公斤".format(weight))

print(f"你的BMI是: {bmi:.2f}")
print("您的體態為:",end="")
if bmi < 18.5:
    print("體重不足")
elif 18.5 <= bmi < 25:
    print("正常")
elif 25 <= bmi <=30 :
    print("過重")
elif(bmi>30):
    print("肥胖")

#%% 第三題
a = int(input ("請輸入a:"))
b = int(input ("請輸入b:"))
Sum=0
for i in range(a,b+1):
    Sum+=i
print("a開始連加到b的總和:",Sum)
    

