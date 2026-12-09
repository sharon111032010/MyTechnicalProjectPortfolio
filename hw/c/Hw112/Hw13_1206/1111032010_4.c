/*Hw8-4
  請以C語言撰寫，假設在程式碼裡宣告有如下的字串陣列：
  char str[2][20]={"Time is money","Have a good time"}
  試利用指標常數str，配合puts() 函數，將字串陣列裡的每一個字串列印出來。
  請上傳 hw8-4-學號.c 和 執行結果圖 hw8-4-學號.jpg
*/
#include <stdio.h>
int main (void){
    char str[2][20]={"Time is money","Have a good time"};
    puts(str[0]);
    puts(str[1]);
}
