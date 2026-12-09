import random
from Base import BaseCanvas
class Heart(BaseCanvas):
    def __init__(self):
        super().__init__()
        #改變牌的順序
        card=["A","2","3","4","5","6","7","8","9","T","J","Q","K"]
        color=["梅花","菱形","愛心","黑桃",]
        self.change_cards(color,card)# 改排的順序 變成 Ａ～Ｋ
    def heart(self):
        #心臟病
        a=1#1~13的數 用來計算 心臟的跳動
        c=0#1~52的數
        win=0# 贏輸的 判斷
        while ( c!=52 and win!=1):
            if (a>13):# 把心臟歸0
                a=1
            self.shuffle()# 洗牌
            player1=self.poke[c]# 這是卡號
            if ((player1//4)+1==a):#判斷是否遊戲 結束
                win=1
            print(a,self.poke_color[(player1%4)],self.poke_card[player1//4],end='\n')
            a+=1
            c+=1
        # 下 隨機判斷輸贏
        b=random.randint(1,2)
        #print(b)
        if b==1 :
            print('玩家獲勝')
        else :
            print('電腦獲勝')
        
        
        '''
        player1=self.poke[random.randint(0,51)]
        player2=self.poke[random.randint(0,51)]
        win=0
        if ( player1 > player2 ):
            win=1
        else :
            win=2
        print("player1 : ",self.poke_color[(player1%4)],self.poke_card[player1//4]," player2 : ",self.poke_color[(player2%4)],self.poke_card[player2//4],', player',win,': 獲勝',sep='')
        '''
test1=Heart()
test1.heart()
