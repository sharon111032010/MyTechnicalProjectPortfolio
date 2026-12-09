/*
 * 以C語言撰寫，由鍵盤輸入二個正整數後撰寫int mod(int x, int y) 函數，
 * 計算並顯示x/y的餘數.
 * 請上傳 hw6-1-學號.c 和 執行結果圖 hw6-1-學號.jpg
*/
#include <stdio.h>
#include <stdlib.h>
int mod(int,int);
int main (void){
    int x,y;

    printf("pleace input a number x (x mod y):");
    scanf("%d",&x);
    printf("pleace input a number y (x mod y):");
    scanf("%d",&y);
    mod(x,y);
    //system("pause");
    return 0;
}
int mod(int x,int y){
    printf("x mod y=%d",x%y);
    return 1;
}
