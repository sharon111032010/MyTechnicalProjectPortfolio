/*
 *Hw8-3
  請以C語言撰寫一程式，利用指標的算術運算來找出一維整數陣列中，
  元素最大值的索引值與最小值的索引值（一維整數陣列的元素值請自行設定）。
  請上傳 hw8-3-學號.c 和 執行結果圖 hw8-3-學號.jpg */
#include <stdio.h>
int max(int *arr, int sizeArr);
int min(int *arr ,int sizeArr);
int main (void){

    int num[]={1,3,5,6,83,5,67,4} ;
    min(num,8);
    max(num,8);

    return 0;
    
}
int min(int *arr,int sizeArr){
    int min = *arr ;
    //printf("*arr= %d",*arr);

    for(int i = 0 ;i<sizeArr;i++){
       //printf("arr [%d]\n",*(arr+i)); 
       //printf("arr [%d]\n",arr[i]);
       if (min > *(arr+i)){
           min= *(arr+i);
       }
    }
    printf("min= %d\n",min);
    return min;
}
int max (int *arr , int sizeArr){
    int max = *arr;
    for(int i = 0 ;i<sizeArr;i++){
       if (max < *(arr+i)){
           max= *(arr+i);
       }
    }
    printf("max= %d\n",max);
    return max;
}
