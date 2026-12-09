/*
 * 請以C語言撰寫，自訂標頭檔area.h，選擇1. 圓面積2. 長方形3. 三角形面積後，輸入1.半徑2. 長和寬3. 底和高，計算並顯示面積結果。

請上傳 hw6-3-學號.c 和 執行結果圖 hw6-3-學號.jpg
 * */
#include <stdio.h>
//#include <area.h>
#include "/Users/sharon/doc/sC/Hw112/Hw11_1121/area.h"
int main (void ){
    int chouse;
    int r;
    int h,w;
    int h_2,w_2;
    printf("選擇 : 1.圓面積 2.長方形 3.三角形面積:");
    scanf("%d",&chouse);
    switch (chouse){
        case 1 :
            printf("請輸入半徑：");
            scanf("%d",&r);
            printf("圓面積為：%f",CIR(r));
            break;
        case 2 :
            printf("請輸入長：");
            scanf("%d",&h);
            printf("請輸入寬：");
            scanf("%d",&w);
            printf("長方形面積為：%d",RT(h,w));
            break;
        case 3 :
            printf("請輸入底：");
            scanf("%d",&w_2);
            printf("請輸入高：");
            scanf("%d",&h_2);
            printf("三角形面積為：%f",TA(h_2,w_2));
            break;
    }

}
