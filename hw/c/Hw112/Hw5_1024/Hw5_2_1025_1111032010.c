#include <stdio.h>
#include <stdlib.h>
int main(void){
    int r ;
    printf("請輸入圓求半徑：");
    scanf("%d",&r);
    //printf("%d,%f",r,3.0/4.0);
    printf("圓形體積為:%f",((4.0/3.0)*3.14)*r*r*r);
}
