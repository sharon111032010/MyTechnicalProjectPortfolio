import random
from Base import BaseCanvas
class Than(BaseCanvas):
    def __init__(self):
        super().__init__()
        #下-----不知道考試時需不需要改!!
        '''
        #改變牌的順序
        card=["A","2","3","4","5","6","7","8","9","T","J","Q","K"]
        color=["梅花","菱形","愛心","黑桃",]
        self.change_cards(color,card)# 改排的順序 變成 Ａ～Ｋ
        '''
    def than(self):
        #比大小
        player1=self.poke[random.randint(0,51)]
        player2=self.poke[random.randint(0,51)]
        win=0
        if ( player1 > player2 ):
            win=1
            print("player1 : ",self.poke_color[(player1%4)],self.poke_card[player1//4],"\nplayer2 : ",self.poke_color[(player2%4)],self.poke_card[player2//4],'\nplayer',win,' 獲勝',sep='')
        elif (player1==player2):
            print('平手')
        else :
            win=2
            print("player1 : ",self.poke_color[(player1%4)],self.poke_card[player1//4],"\nplayer2 : ",self.poke_color[(player2%4)],self.poke_card[player2//4],'\nplayer',win,' 獲勝',sep='')

test1=Than()
test1.than()
    
