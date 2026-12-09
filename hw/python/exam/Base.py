import random
class BaseCanvas():
    poke_color=["梅花","菱形","愛心","黑桃",]
    poke_card=["3","4","5","6","7","8","9","T","J","Q","K","A","2"]
    poke=[]#暫存牌序列
    a=0# 建構元啟動時 代替數字跳動的 計數器
    #b=0# 找不到要幹嘛
    def __init__(self):
        # 給暫存牌 序列號
        for i in range (4):
            for o in range(13):
                self.poke.append(self.a)
                self.a+=1
        # poke=list(range(0,52) #這比上面好用
    # 改變 卡牌的 排號大小 或順序 或規則 的 方法
    def change_cards(self,color,card):
        self.poke_color=color
        self.poke_card=card
    # print 出牌 （考試時要注意 ！！！ 因為 這裡 的 會和 發牌搞混
    def Licensing(self,people=4,much=13):
        self.people=people
        self.much=much
        #發牌
        # 這裡要寫 決定發牌人數及張數
        for i in range(self.people):
            print("player[",i+1,"]:",end="  ")
            for j in range(self.much):
                print(self.poke_color[self.poke[j+i*self.much]%4],self.poke_card[self.poke[j+i*self.much]//4],end=' ' )
            print()
    # 看牌的排序方式 方式 比較特別 和當初自己理解的不太依樣 所以自己會要印出來看
    def showtrue(self):
        #看整齊的牌
        for i in range(13):
            for o in range(4):
                print(self.poke_color[o]+self.poke_card[i],end=" ")
            print()
    #洗牌
    def shuffle(self):
        #洗牌
        for i in range(1000):
            stat=self.poke[random.randint(0,51)]#存牌
            self.poke.remove(stat)#刪牌
            self.poke.insert(random.randint(0,51),stat)#隨機放牌
    def printPoke(self,card):
        print(self.poke_color[self.poke[card]%4],self.poke_card[self.poke[card]//4],end=' ' )
        return card
'''
test=BaseCanvas()
test.showtrue()
test.printPoke(5)
test.shuffle()
print(test.poke)
test.shuffle()
test.Licensing()
test.Licensing(4,5)
'''

