#include <stdio.h>
#include <stdlib.h>
//1111032010_3
int main (void){
	int score;
	printf("input your score:");
	scanf("%d",&score);
	// >=60 +10 ; <60+5 ; >90 =>100; 
	if(score>60 && score<90){
		score+=10;
	}else if (score<60){
		score+=5;
	}else if (score<=100 && score>=90){
		score=100;
	}
	printf("reise score is :%d\ngrade is:",score);
	switch (score/10){
		case 10:
		case 9:
			printf("A class \n");
			break;
		case 8:
			printf("B class \n");
			break;
		case 7:
			printf("C class \n");
			break;
		case 6:
			printf("D class \n");
			break;
		default :
			printf("E class \n");
			break;
	}
	
	system("pause");
	return 0 ;
} 
