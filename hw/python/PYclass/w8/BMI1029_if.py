    """
    過重：24≦BMI＜27
輕度肥胖：27≦BMI＜30
中度肥胖：30≦BMI＜35
重度肥胖：BMI≧35　
    """
height = int (input("input height(cm):"))
weight = int (input("input weight(kg):"))
BMI =weight/(height/100)**2
print("{:.2f}".format(BMI))
if(BMI<18.5):
    print("體重 過輕")
elif(BMI<24):
    print("正常 範圍")
elif(BMI＜27):
    print("過重")
elif(BMI＜30):
    print("輕度肥胖")
elif(BMI＜35):
    print("中度肥胖")
elif(BMI>=35):
    print("重度肥胖")
else:
    print("異常")


