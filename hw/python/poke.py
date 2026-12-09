#庫克牌
import random
poke_color=["梅花","菱形","愛心","黑桃",]
poke_card=["3","4","5","6","7","8","9","T","J","Q","K","A","2"]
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

list_my1 = [47]
list_my2 = [13]
list_my3 = [43]
list_my4 = [15]
data_list=[47,13,43,15]
count = 0
count1 = 0
count2 = 0
count3 = 0
sorted_list = poke1.copy()

for l in range(len(data_list)):
    for j in range(52):
        if (data_list[l]==-1):
            continue
        if (sorted_list[j] == data_list[i] and j//13 != l%4):
            tmp = sorted_list[13*(l%14)+(l//4)]
            sorted_list[13*(l%4)+(l//4)] = sorted_list[j]
            sorted_list[j]=tmp

for i in range(4):
    for j in range(13):
        for k in range(j,13):
            if (sorted_list[i*13 + j] > sorted_list[i*13 + k]):
                tmp = sorted_list[i*13 + j]
                sorted_list[i*13 + j] = sorted_list[i*13 + k]
                sorted_list[i*13 + k] = tmp 
"""
for i in range(4):
    #基準
    for j in range(13):
        for k in range(j, 13):


             
            if (sorted_list[i*13 + j] > sorted_list[i*13 + k]):
                tmp = sorted_list[i*13 + j]
                sorted_list[i*13 + j] = sorted_list[i*13 + k]
                sorted_list[i*13 + k] = tmp 
            
            for l in list_my1:
                if (sorted_list[i*13 + j] == l and i != 0):
                    tmp = sorted_list[0+count]
                    sorted_list[0+count] = sorted_list[i*13 + j]
                    sorted_list[i*13 + j] = tmp
                    count += 1

            for l in list_my2:
                if (sorted_list[i*13 + j] == l and i != 1):
                    tmp = sorted_list[13+count1]
                    sorted_list[13+count1] = sorted_list[i*13 + j]
                    sorted_list[i*13 + j] = tmp
                    count1 += 1

            for l in list_my3:
                if (sorted_list[i*13 + j] == l and i != 2):
                    tmp = sorted_list[26+count2]
                    sorted_list[26+count2] = sorted_list[i*13 + j]
                    sorted_list[i*13 + j] = tmp
                    count2 += 1

            for l in list_my4:
                if (sorted_list[i*13 + j] == l and i != 3):
                    tmp = sorted_list[39+count3]
                    sorted_list[39+count3] = sorted_list[i*13 + j]
                    sorted_list[i*13 + j] = tmp
                    count3 += 1
            """



for i in range(4):
    print("player[",i+1,"]:",end="  ")
    for o in range(13):
        print(poke_color[(sorted_list[o+i*13]%4)]+poke_card[sorted_list[o+i*13]//4],end=" ")       
    print()
