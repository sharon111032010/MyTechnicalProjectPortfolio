import random
poke_color=["梅花","菱形","愛心","黑桃",]
poke_card=["A","2","3","4","5","6","7","8","9","T","J","Q","K"]
poke=[]#所有牌
b=0#暫存牌號
player1=[]#1號的手牌
player2=[]#2號的手牌
#取牌
for i in range (4):
    for o in range(13):
        #poke.append(poke_color[i]+poke_card[o])
        poke.append(b)
        b+=1

#poke1亂數
for i in range(52):
    stat=poke[random.randint(0,51)]#存牌
    poke.remove(stat)#刪牌
    poke.insert(random.randint(0,51),stat)#隨機放牌
b=0
#把排分一半
for i in poke:

    if b<26:
        player1.append(i)
    else :
        player2.append(i)
    b+=1
print(poke,player1,player2,sep='\n')
 
print('歡迎玩21點')
ip=print('是否開始抽牌(n/y)')
while ip=='y':

