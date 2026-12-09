import random
poke_color=["梅花","菱形","愛心","黑桃",]
poke_card=["3","4","5","6","7","8","9","T","J","Q","K","A","2"]
poke1=[]
b=0
player1=[]#1號的手牌
player2=[]#2號的手牌
for i in range (4):
    for o in range(13):
        #poke.append(poke_color[i]+poke_card[o])    #poke的取牌
        poke1.append(b)
        b+=1
#洗牌
for i in range(1000):
    stat=poke1[random.randint(0,51)]#存牌
    poke1.remove(stat)#刪牌
    poke1.insert(random.randint(0,51),stat)#隨機放牌
for i in range(2):
    print("player[",i+1,"]:",end="  ")
    for j in range(2):
        print(poke_color[poke1[j+i*2]%4],poke_card[poke1[j+i*2]//4],end=' ' )
    print()

'''
#看整齊的牌
for i in range(13):
    for o in range(4):
       print(poke_color[o]+poke_card[i],end=" ")
    print()
'''
#print(poke1)
print('雙方持有手牌:')
for i in range(10):
    if i==0 :  
        print("player[",i+1,"]:",end="  ")
    elif i==5:
        print()
        print("player[",2,"]:",end="  ")
    if i<5:
        player1.append(poke1[i])
            
    else :
        player2.append(poke1[i])
         
    print(poke_color[(poke1[i]%4)],poke_card[poke1[i]//4],end=" ")
print()

x=0
for i in range(5):
    x=random.randint(0,4)
    if player1[i]>player2[i]:
        b=1
    else:
        b=2
    print('第',i+1,'回合 => player[1]:',poke_color[(poke1[x]%4)],poke_card[poke1[x]//4],', player[2]:',poke_color[(player2[x]%4)],poke_card[player2[x]//4],',player[',b,']: 獲勝',sep='')
