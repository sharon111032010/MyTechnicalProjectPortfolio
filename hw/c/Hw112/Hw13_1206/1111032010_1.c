/*
 *請以C語言撰寫，假設在程式碼裡有如下的敘述：
  float num=12.6f,*ptr;
  ptr=&num;
  列印出變數num與指標變數ptr的位址，並仿照圖10.2.1繪出變數於記憶體內的配置情形。。
  請上傳 hw8-1-學號.c 和 執行結果圖 hw8-1-學號.jpg
*/
#include <stdio.h>
int main(void){
    float num=12.6f,*ptr;
    printf("num=%f ,*num=X,ptr=X,*ptr=X\n",num);
    ptr=&num;
    printf("num=%f ,*num=X,ptr=%p,*ptr=%f",num,ptr,*ptr);
    return 0;
}
