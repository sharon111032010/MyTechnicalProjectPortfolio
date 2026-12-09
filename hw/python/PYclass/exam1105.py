#%% 第一題(20%):

#提示 已經換下一題 =>輸出好看
print("第一題:")
# 宣告變數 radius 並使其為 使用者輸入並使用函數eval轉換為數字 且輸出提示 
radius = eval(input('Enter the radius: '))
# 宣告變數 area  並予值 => 為面積
area = radius * radius * 3.14159
# 宣告變數 perimeter 並予值 => 為周長
perimeter = 2 * 3.14159 * radius
#格式化輸出 面積 並四捨五入到小數第二位
print('面積 = %.2f'  %(area))
#格式化輸出 周長 並四捨五入到小數第二位
print('週長 = %.2f'  %(perimeter))

#提示=>輸出好看
print()

#%% 第二題(40%):
#提示 已經換下一題 =>輸出好看
print("第二題:")

#宣告變數 height 並使其為 使用者輸入並使用函數int強制轉換為數字 且輸出提示 
height = int (input("請輸入您的身高:"))
#宣告變數 weight 並使其為 使用者輸入並使用函數int強制轉換為數字 且輸出提示 
weight = int (input("請輸入您的體重:"))
#輸出 使用者輸入的 身高
print("身高:",height,"公分")
#輸出 使用者輸入的 體重
print("體重:",weight,"公斤")
#宣告變數 BMI 並予值 計算
BMI =weight/(height/100)**2

#格式化輸出 BMI 並四捨五入到小數第二位
print("您的BMI為: {:.2f}".format(BMI))

#輸出 文字並提示 且此行不換行
print("您的體態為:",end="")

#判斷BMI 範圍 並輸出範圍提示
if(BMI<18.5):
    print("過輕")
elif (BMI>30):
    print("該減重囉")
else :
    print("正常")

#提示=>輸出好看
print()

#%% 第三題(40%)

#提示 已經換下一題 =>輸出好看
print("第三題:")

#宣告變數height 並使其為 使用者輸入並使用函數float強制轉換為數字且輸出提示 
height=float(input("請輸入長方形的高為:"))
#宣告變數 並使其為 使用者輸入並使用函數float強制轉換為數字且輸出提示 
width=float(input("請出入長方形的寬為:"))
#輸出 長方形的高
print("高:{:>8.2f} 公分".format(height))
#輸出 長方形的寬
print("寬:{:>8.2f} 公分".format(width))
#格式化輸出 height 並四捨五入到小數第二位
print("周長:{:>6.2f} 公分".format(height*2+width*2))
#格式化輸出 width 並四捨五入到小數第二位
print("面積:{:>6.2f} 平方公分".format(height*width))
