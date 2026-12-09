/*
 *請以C語言撰寫改良版氣泡排序法，輸入一維陣列10個元素，
  請印出排序前和排序後結果，每次搜尋也請印出。
  請上傳 hw7-3-學號.c 和 執行結果圖 hw7-3-學號.jpg
 * */
#include <stdio.h>
int main (void){
    int temp;
    int arr[10]={55,33,99,22,88,11,44,77,0,66};
    printf("排序前：");
    for (int i=0;i<10-1;i++){
        for(int o =0 ;o<10;o++){
            printf("%d , ",arr[o]);
        }
        printf("\n");
        for (int j=0;j<10-i-1;j++){
            if(arr[j] > arr[j+1]){
            temp = arr[j];
		    arr[j] = arr[j+1];
			arr[j+1] = temp;
            }
        }
    }
    printf("排序後：");
    for(int o =0 ;o<10;o++){
        printf("%d , ",arr[o]);
    }
    printf("\n");
    return 0;
}
