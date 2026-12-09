#include <stdio.h>
#include <stdlib.h>
int main(void){
    printf("請輸入成績：");
    int score ;
    scanf("%d",&score);
    if(score>0 && score<100){
        if(score>=40 && score <=59){
            printf("需要補考！");
        }else if(score<=39){
            printf("成績不及格！");
        }
    }else{
        printf("成績輸入異常");
    }
}
