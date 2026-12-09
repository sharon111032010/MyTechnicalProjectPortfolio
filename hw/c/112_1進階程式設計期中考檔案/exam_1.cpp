#include <stdio.h>
#include <stdlib.h>
//1111032010_1
int main (void){
	int a,b,c;
	printf("plaese input number:");
	scanf("%d",&a);
	printf("plaese input number:");
	scanf("%d",&b);
	printf("plaese input number:");
	scanf("%d",&c);
	// (1) if a>=60 && a <100 print=>1 else pirnt=>0
    printf(a>=60 && a<100?"1\n":"0\n");
    /*
	if (a>=60 && a<100){
		printf("1\n");
	}else{
		printf("0\n");
	}
    */
	// (2)pirnt b+1 / 10 
	printf("%f\n",(b+1)/10.0);
	// (3) if a > c ; print=> a else print c
    a>c?printf("%d\n",a):printf("%d\n",c);
    /*
	if (a>c){
		printf("%d\n",a);
	}else {
		printf("%d\n",c); 
	}
    */
	//printf("%d %d %d",a,b,c);
	system("pause");
	return 0 ;
} 
