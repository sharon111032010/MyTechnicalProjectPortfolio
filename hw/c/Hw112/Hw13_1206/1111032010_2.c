/*
 *Hw8-2
  請以C語言撰寫，試修改prog10_5，使得在程式碼6~18行中，每執行完一行，
  便能印出變數a、b、ptr1、*ptr1、ptr2與 *ptr2的值。
  請上傳 hw8-2-學號.c 和 執行結果圖 hw8-2-學號.jpg */
#include <stdio.h>
int main (void ) {
    int a=5 ,b=10 ;
    printf("a=%d ,b=%d , ptr1=X ,*ptr1=X,ptr2=X,*ptr2=X \n",a,b);
    int *ptr1,*ptr2;
    printf("a=%d ,b=%d , ptr1=X ,*ptr1=X,ptr2=X,*ptr2=X \n",a,b);
    ptr1=&a;
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=X,*ptr2=X \n",a,b,ptr1,*ptr1);
    ptr2=&b;
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    *ptr1=7;//ptr值改 => a 改
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    *ptr2=32;
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    a=17; //a change ptr change
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    ptr1=ptr2;// ptr1 => b ; a 不變
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    *ptr1=9; // ptr1,b,ptr2 = 9 
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    ptr1=&a; //*ptr= a ,b ptr2 =9
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    a=64;//*ptr1,a = 64; b ptr2=9
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    *ptr2=*ptr1+5;// *ptr2,b=69 ;ptr1,a = 64
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);
    ptr2=&a;// *ptr2 , a ,*ptr1=64 ;b = 69
    printf("a=%d ,b=%d , ptr1=%p ,*ptr1=%d,ptr2=%p,*ptr2=%d \n",a,b,ptr1,*ptr1,ptr2,*ptr2);

    return 0;
}
