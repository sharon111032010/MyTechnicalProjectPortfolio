/*
 *Hw8-5
  請以C語言撰寫，試修改第9章的範例prog9_10，
  使得第16行矩陣相加的運算是以指標的方式來撰寫。
  請上傳 hw8-5-學號.c 和 執行結果圖 hw8-5-學號.jpg
 */
#include <stdio.h>
int * plusArr(int arr1[][3],int arr2[][3]);
int main (void){
    int A[2][3]={{1,2,3},{4,5,6}};
    int B[2][3]={{1,2,3},{4,5,6}};
    plusArr(A,B);
    return 0;
}
int * plusArr(int arr1[][3] , int arr2[][3]){
    for(int i = 0;i<2;i++){
        for(int j = 0;j<3;j++){
            printf("A[%d][%d]+B[%d][%d]=%d\n",i,j,i,j,arr1[i][j]+arr2[i][j]);
            //printf("%d %d",i,j);
        }
    }
    return NULL;
}
