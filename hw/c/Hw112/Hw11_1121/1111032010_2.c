/*
 * 以遞迴的方式撰寫函數，
    (1)    int sum(int n)
    sum(n) = n+sum(n-1)， sum(1)=1。
    計算1+2+3+…+n的值。
    (2) int rsum(int n)
    計算1*2+2*3+3*4+…+(n-1)*n的值。
    請上傳 hw6-2-學號.c 和 執行結果圖 hw6-2-學號.jpg
 * */
#include <stdio.h>
int sum(int);
int rsum(int);
int main(void){
    int n=4;
    printf("sum(5)=%d\n",sum(5));
    printf("rsum(5)=%d\n",rsum(5));
    return 0;
}
int sum (int n){
    if (n==1){
        return 1;
    }
    return n+sum(n-1);
} 

int rsum(int n){
    if(n==1 ){
        return 1;
    }else if (n==2){return 2;}
    return n*(n-1)+rsum(n-1);
}
