def calculate_bmi(weight, height):
    bmi = weight / ((height/100) ** 2)
    return bmi

weight =float(input("請輸入體重 (公斤): "))
height =float(input("請輸入身高 (公尺): "))
bmi = calculate_bmi(weight, height)

print(f"你的BMI是: {bmi:.2f}")

if bmi < 18.5:
    print("你過輕。")
elif 18.5 <= bmi < 24:
    print("你的體重正常。")
elif 24 <= bmi <27 :
    print("過重")
elif 27 <= bmi < 30:
    print("輕度肥胖")
elif 30 <= bmi < 35:
    print("中度肥胖")
else:
    print("重度肥胖。")
