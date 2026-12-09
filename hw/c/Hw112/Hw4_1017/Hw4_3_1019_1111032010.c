#include <stdio.h>
#include <stdlib.h>
int main(void){
    char str[25];
    printf("請輸入字串:");

    //gets(str);//接收字串

    //scanf("%s\n",str);// 不能允許有空格
    
    //使用 %24[^\n] 來限制最多輸入 24 個字元，包括空格，以留出一個字元用於 null 終止字符
    scanf(" %24[^\n]", str);
    printf("輸入字串為:%s\n",str);
}
