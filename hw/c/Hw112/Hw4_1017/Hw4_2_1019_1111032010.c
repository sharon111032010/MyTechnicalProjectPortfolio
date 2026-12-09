#include <stdio.h>
#include <stdlib.h>
int main (void){

    char hex[20];
    int decimal, octal;

    printf("請輸入一個十六進位整數: ");
    scanf("%s", hex);

    // 將十六進位轉換為十進位
    sscanf(hex, "%x", &decimal);
    printf("十進位: %d\n", decimal);

    // 將十六進位轉換為八進位
    octal = decimal;
    printf("八進位: %o\n", octal);

    printf("請輸入一個八進位整數: ");
    scanf("%s", hex);

    // 將八進位轉換為十進位
    sscanf(hex, "%o", &decimal);
    printf("十進位: %d\n", decimal);

    // 將十進位轉換為十六進位
    printf("十六進位: %X\n", decimal);

    
}
