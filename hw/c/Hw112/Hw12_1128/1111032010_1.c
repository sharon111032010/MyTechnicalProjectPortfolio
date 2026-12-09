/*
 * Hw7-1
    請以C語言撰寫，輸入一維陣列元素N，輸入N筆成績資料後計算並顯示平均成績。
    請上傳 hw7-1-學號.c 和 執行結果圖 hw7-1-學號.jpg
 * */
#include <stdio.h>
int main (void){
    int n,sum=0;
    printf("要輸入幾筆資料？：");
    scanf("%d",&n);
    int a[n];
    for (int i =0 ;i<n;i++){
        printf("請輸入第%d筆成績:",i+1);
        scanf("%d",&a[i]);
        sum+=a[i];
    }
    printf("平均成績為%f",sum/(float)n);
    return 0;
}
