#include <stdio.h>
#include <stdlib.h>
int main (void){
    int a , b;
    char oper ;
    printf("請輸入運算式:");
    scanf("%d%c%d",&a,&oper,&b );
    switch (oper){
        case '+':
            printf("%d %c %d = %d\n",a,oper,b,a+b);
            break;
        case '-':
            printf("%d %c %d = %d\n",a,oper,b,a+b);
            break;
        default:
            printf("輸入讀取錯誤\n");
            break;
        case '*':
            printf("%d %c %d = %d\n",a,oper,b,a+b);
            break;
        case '/':
            printf("%d %c %d = %d\n",a,oper,b,a+b);
            break;
    }
    
    //system("pouse");
    return 0;
}

