#include <stdio.h>
#include <stdlib.h>
//1111032010_4
int main (void){
	int num,i,
	sum=0;
	do{
        printf("please input a  positive integer:");
		scanf("%d",&num);
	}while(num<0);

    num%2==0?i=2:i=1;
    while (i<=num){
		sum+=i;			
        i+=2;
	}
    /*
	if(num%2==0){
		// print 2+4+6 ... +num
		for (int i = 2 ; i<=num;i+=2){
			sum+=i;			
		}
	}else{
		// 1+3+5...+num 
		for (int i = 1;i<=num;i+=2){
			sum+=i;
		}
	}
    */
	//output sum
	printf("sum:%d\n",sum);
	system("pause");
	return 0 ;
} 
