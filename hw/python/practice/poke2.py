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
        #poke.append(poke_color[i]+poke_card[o])    #poke的取牌
        poke1.append(b)
        b+=1

#洗牌
"""
for i in range(52):
    stat=poke[random.randint(0,51)]#存牌
    poke.remove(stat)#刪牌
    poke.insert(random.randint(0,51),stat)#隨機放牌
"""
#poke1洗牌
for i in range(52):
    stat=poke1[random.randint(0,51)]#存牌
    poke1.remove(stat)#刪牌
    poke1.insert(random.randint(0,51),stat)#隨機放牌
for i in range(13):
    for o in range(4):
       print(poke_color[o]+poke_card[i],end=" ")
    print()
#發牌
"""
for i in range(4):
  
    print("玩家[",i+1,"]:",end="  ")

    for o in range(13):
        #print(poke_color[i]+poke_card[o],end=" ")
        print(poke[a],end=" ")
        a+=1
        print(a,end=" ")
    print() 
"""
#發牌
for i in range(4):
    print("player[",i+1,"]:",end="  ")
    for o in range(13):
        print(poke_color[(poke1[o+i*13]//13)],poke_card[poke1[o+i*13]%13],end=" ")       
        #print(poke_color[(poke1[o+i*13]//13)],poke_card[poke1[o+i*13]-(poke1[o+i*13]//13)*13],end=" ")
    print()
#存牌
for i in range(13):
    player1.append(poke1[i])
for i in range(13,26):
    player2.append(poke1[i])
for i in range(26,39):
    player3.append(poke1[i])
for i in range(39,52):
    player4.append(poke1[i])
#比大小 player[0~12]%13  

list_1=[]
player5=[]
for i in range(4):
    if i==0:
        list_1=player1
    elif i==1:
        list_1=player2
    elif i==2:
        list_1=player3
    elif i==3:
        list_1=player4
    
    for c in range(13):   
        b=0
        a=0
        while b!=(len(list_1)-1) and a!=(len(list_1)-1): 
            if (list_1[b])%13>(list_1[a])%13:
                if a>b:
                    a=a+1
                elif b>a:
                    a=b+1
            elif (list_1[b])%13<(list_1[a])%13 :
                if a>b:
                    b=a+1
                elif b>a:
                    b=b+1
            elif (list_1[b])%13==(list_1[a])%13:
                    a=a+1

        #予值
        if (list_1[a])%13>(list_1[b])%13:
            player5.append(list_1[a])
            del list_1[a]
        elif (list_1[a])%13<(list_1[b])%13:
            player5.append(list_1[b])
            del list_1[b]
        else:#比花色大小
            if ((list_1[b])//13)>((list_1[a])//13):
                player5.append(list_1[b])
                del list_1[b]
                
        
            elif ((list_1[b])//13)<((list_1[a])//13) :
                player5.append(list_1[a])      
                del list_1[a]
            else :
                player5.append(list_1[a])      

                
    if i==0:
        player1=player5
    elif i==1:
        player2=player5
    elif i==2:
        player3=player5
    elif i==3:
        player4=player5
    player5=[]
list_1=[]
#整理發牌
for i in range(4):
    list_1=[]
    if i==0:
        list_1=player1
    elif i==1:
        list_1=player2
    elif i==2:
        list_1=player3
    elif i==3:
        list_1=player4
    print("player[",i+1,"]:",end="  ")
    for o in range(13):
        
           print(poke_color[(list_1[o]//13)]+poke_card[list_1[o]%13],end=" ")       
        #print(poke_color[(poke1[o+i*13]//13)],poke_card[poke1[o+i*13]-(poke1[o+i*13]//13)*13],end=" ")
    print()


        
