#include <stdio.h>
#include <stdlib.h>
int main (){
    printf("請輸入英文字母: ");
    char ch ;
    scanf("%c",&ch);
    if(ch>=65 && ch<=90){
        printf("change is %c \n",(ch+32));
    }else if (ch>=97 && ch<=122){
        printf("change is %c \n",(ch-32));
    }
    
    //system("pause");
    return 0;
}

