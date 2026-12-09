/*
 *hw9-1

請以C語言撰寫，依下列的題目作答：

(a)試撰寫一程式，建立一日期結構date，其成員包括year（年份）、month（月份）及day（日期），型態皆為整數。

(b)宣告一個結構date型態的變數holiday，並設定初值為 {2023, 12, 9}。

(c)宣告一個結構date型態的變數festival，並可由鍵盤輸入數值來設定變數festival的year成員為2023、month成員為12與day成員為24。

(d)以mm/dd/yyyy的格式印出結構holiday與festival的值。mm代表月份，佔有2格；dd代表日期，佔有2格；yyyy代表年份，佔有4格，如12/09/2023。

(e)結構date型態的變數佔了多少個位元組？

請上傳 hw9-1-學號.c 和 執行結果圖 hw9-1-學號.jpg

 * */
#include <stdio.h>
struct data{
    int year; 
    int month;
    int day;
}holiday = {2023,12,9};
int main(void){
    struct data festival ;
    printf("input a year:");
    scanf("%d",&festival.year);
    printf("input a month:");
    scanf("%d",&festival.month);
    printf("input a day:");
    scanf("%d",&festival.day);
    printf("%2d/%2d/%4d\n",festival.month,festival.day,festival.year);
    printf("%2d/%2d/%4d\n",holiday.month,holiday.day,holiday.year);
    printf("%lu",sizeof festival);
    return 0;
}
