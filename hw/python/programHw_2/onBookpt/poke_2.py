#庫克牌
import random
poke_color=["梅花","菱形","愛心","黑桃",]
poke_card=["A","2","3","4","5","6","7","8","9","T","J","Q","K",]
poke=[]#所有牌
poke1=[]#卡牌記號
stat=0#洗牌時的暫存空間
a=0#比大小時的暫存空間
b=0#1的牌號
player1=[]#1號的手牌
player2=[]#2號的手牌
player3=[]#3號的手牌
player4=[]#4號的手牌
#取牌
for i in range (4):
    for o in range(13):
        #poke.append(poke_color[i]+poke_card[o])
        poke1.append(b)
        b+=1

#poke1亂數
for i in range(52):
    stat=poke1[random.randint(0,51)]#存牌
    poke1.remove(stat)#刪牌
    poke1.insert(random.randint(0,51),stat)#隨機放牌

#發牌
for i in range(4):
    print("player[",i+1,"]:",end="  ")
    for o in range(13):
        print(poke_color[(poke1[o+i*13]%4)],poke_card[poke1[o+i*13]//4],end=" ")       
    print()

print("-------------------------------整理後-----------------------------------")
list_my = [0, 1, 2, 3, 48, 49, 50, 51]
count = 0
sorted_list = poke1.copy()
for i in range(4):
    #基準
    for j in range(13):
        for k in range(j, 13):
            for l in list_my:
                if (sorted_list[i*13 + j] == l and i != 3):
                    tmp = sorted_list[39+count]
                    sorted_list[39+count] = sorted_list[i*13 + j]
                    sorted_list[i*13 + j] = tmp
                    count += 1
                
            if (sorted_list[i*13 + j] > sorted_list[i*13 + k]):
                tmp = sorted_list[i*13 + j]
                sorted_list[i*13 + j] = sorted_list[i*13 + k]
                sorted_list[i*13 + k] = tmp 


for i in range(4):
    print("player[",i+1,"]:",end="  ")
    for o in range(13):
        print(poke_color[(sorted_list[o+i*13]%4)],poke_card[sorted_list[o+i*13]//4],end=" ")       
        #print(str(poke1[o+i*13]//13)+"-"+str(poke1[o+i*13]%13),end=" ")       
        #print(poke_color[(poke1[o+i*13]//13)],poke_card[poke1[o+i*13]-(poke1[o+i*13]//13)*13],end=" ")
    print()
