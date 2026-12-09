#include <stdio.h>
#include <stdlib.h>
int main(void){

    int catCount,dogCount;

    printf("請輸入你有幾隻狗:");
    scanf("%d",&catCount);

    printf("請輸入你有幾隻貓:");
    scanf("%d",&dogCount);

    printf("你有 %d 隻貓 %d 隻狗\n",catCount,dogCount);

//    system("read -p 'Press Enter to continue ...' var");

    return 0 ;
}
