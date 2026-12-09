import random
from Base import BaseCanvas
class Point10_5(BaseCanvas):
    count=[1,2,3,4,5,6,7,8,9,10,0.5,0.5,0.5]
    def __init__(self):
        super().__init__()
        #改變牌的順序
        card=["A","2","3","4","5","6","7","8","9","T","J","Q","K"]
        color=["梅花","菱形","愛心","黑桃",]
        self.change_cards(color,card)# 改排的順序 變成 Ａ～Ｋ
    def point10_5(self):
        #10點半
        isTrue='y'
        while( isTrue!='n'):
            win='y'# 判斷玩家輸的 
            #player1=self.poke[c]# 這是卡號
            self.shuffle()# 洗牌 要放前面
            #print(self.poke_card,self.poke_color) #測試用
            c=2#1~52的數
            true='y' #玩家結束發牌訊號
            num_p=self.count[self.poke[0]//4]# 玩家大小 這個不要放太前面
            num_c=self.count[self.poke[1]//4] # 電腦大小
            lis_p='玩家牌為：'+self.poke_color[self.poke[0]%4]+self.poke_card[self.poke[0]//4]+" "#玩家的列印串列
            lis_c='莊家牌為：'+self.poke_color[self.poke[1]%4]+self.poke_card[self.poke[1]//4]+" "
            print('玩家牌為：',end=' ' )#格式輸出
            self.printPoke(0)# 這是print 出第 幾張排 可接收回傳值
            #print(num_p,end='')#測試用
            print('\n莊家牌為：',end=' ' )
            self.printPoke(1)# 發牌輸出
            #print(num_c,end='')#測試用
            #print('\n',num_p,num_c)#測試用
            #玩家加牌的不限定大小回圈
            while (true!='n'):
                if (num_p>10.5):#判斷玩家是否超過10點
                    true='n'
                    print('\n牌爆了喔呦')
                    win='n'
                if (true=='n'):#判斷是否需要結束
                    break
                else :
                    pass
                true=input("\n是否要加牌? (y/n)")
                if (true=='n'):#判斷是否需要結束
                    break
                num_p+=self.count[self.poke[c]//4]#玩家加排數字
                print(lis_p,end=' ')#印出玩家大小牌
                self.printPoke(c)# 發牌
                lis_p+=self.poke_color[self.poke[c]%4]+self.poke_card[self.poke[c]//4]+' '#玩家文字串列累加
                print('\n',num_p,num_c)#測試大小
                c+=1# 計數器
            #print(num_p,num_c)#測試用
            for i in range(random.randint(0,2)):
                #print(i)
                lis_c+=" "+self.poke_color[self.poke[i+c]%4]+self.poke_card[self.poke[c+i]//4]#字串累加
                num_c+=self.count[self.poke[c+i]//4] # 加電腦大小 放在後面！！！！！
                print(i+c,i,c)
            print(lis_p)
            print(lis_c,"\n")
            #判斷輸贏
            if((num_p>num_c or num_c>10.5)and win=='y' ):
                #print('玩家：',num_p,'> 電腦',num_c,'or 電腦:',num_c,'>21')
                print('\n你贏了呦～')
            elif ( num_p<num_c or num_p>10.5):
                #print('玩家：',num_p,'< 電腦',num_c,'or 玩家:',num_p,'>21')
                print('\n你輸了')
            elif(num_p==num_c):
                print('\n平手')
            else:
                print('奇怪')
            print(num_p,num_c)#測試用
            isTrue=input('是否再次遊戲(y/n)\n')
test1=Point10_5()
test1.point10_5()
