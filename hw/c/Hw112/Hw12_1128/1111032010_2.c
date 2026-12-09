/*
 *請以C語言撰寫，二維陣列A進行轉置矩陣(Transpose)。
  請上傳 hw7-2-學號.c 和 執行結果圖 hw7-2-學號.jpg
 * */
#include <stdio.h>
int main (void){
    int arr[3][3]={{1,2,3},
                   {4,5,6},
                   {7,8,9}};
    //printf("%lu",sizeof(arr));
    for(int i = 0 ; i<3;i++){
        for (int j=0;j<3;j++){
            printf("%d",arr[j][i]);
        }
        printf("\n");
    }
    return 0;
}

