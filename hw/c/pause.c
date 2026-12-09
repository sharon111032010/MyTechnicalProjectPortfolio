#include <stdio.h>
#include <stdlib.h>
int main(void){

    int month=9;
    int day = 19; 
    // show the month,day
    printf("Hello ! Today is %d , %d.\n",month,day);

    //可以暫停程式
    // ->sh 
    // ->alias pause='echo "Press Enter to continue ..."; read'
    system("read -p 'Press Enter to continue ...' var");


    return 0 ;
}
