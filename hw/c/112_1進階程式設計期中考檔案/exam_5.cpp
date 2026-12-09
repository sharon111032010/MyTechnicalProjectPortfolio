#include <stdio.h>
#include <stdlib.h>
//1111032010_5
int main (void){
	int n=0,
	yourNum=0,
	player1=0,player2=0,player3=0;//候選人票數
	//共五票 
	while (n<5){
		//列舉候選人 
		printf("(1)小菜\n(2)小王\n(3)小史\n");
		printf("請你投票:");
		scanf("%d",&yourNum);
		printf("\n");
		//位候選人加票  
		switch (yourNum){
			case 1:
				player1+=1;
				break; 
			case 2:
				player2+=1;
				break; 
			case 3:
				player3+=1;
				break; 
			default:
				printf("錯誤投票為廢票\n");
				break;
		}
		//輸出候選人當前票數 
		printf("小菜得票數%d\n小王得票數%d\n小史得票數%d\n\n",player1,player2,player3);
		n++;
	}
	system("pause");
	return 0 ;
} 
