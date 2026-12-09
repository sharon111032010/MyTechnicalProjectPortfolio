import random
color=['梅','方','紅','黑']
card=['A','2','3','4','5','6','7','8','9','T','J','Q','K']
poke=list(range(52))
random.shuffle(poke)   
for i in range(4):
    print('User[0'+str(i+1)+']: ',end='')
    for o in range(13):
        print(color[poke[o+i*13]%4],card[poke[o+i*13]%13],sep='',end=' ')
    print()
        
        


