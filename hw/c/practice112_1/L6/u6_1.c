//鍵盤輸入一個字元，若是數字輸出“此字元是數字”
//若是英文字母則反之
#include <stdio.h>
#include <stdlib.h>
int main(void){
    char c;
    printf("please input a char:");
    scanf("%c",&c);
    
    //printf("%d",c);
    if(c>=48 && c<=57){
        printf("此字元是數字\n");
    }else{
        printf("此字元是英文\n");
    }
    

    //system("pause");
    return 0;
}
