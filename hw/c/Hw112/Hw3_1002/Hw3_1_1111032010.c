#include <stdio.h>
#include <stdlib.h>
int main (){
    char ch =7;
    char cc='\a';
    /*
    for(int i = 0 ; i<=10 ;i++){
        printf("%c",ch);
        system("read -p 'Press Enter to continue ...' var");
    }
    //怪啊～～
    */
    printf("%c",ch);
    // printf("%c",ch); // 幾乎同時發出聲音
    system("pause");
    return 0;
}
