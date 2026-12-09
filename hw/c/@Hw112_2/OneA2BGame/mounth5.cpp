#include <stdio.h>

//判斷是否為閏年
int isLeapYear(int year);
//傳回這一天是星期幾
int getWeekday(int year, int month, int day);
int getWeekday(int year, int month, int day, int offset);
//根據輸入的year, month以及offset印出月歷
int printMonthCalendar(int year, int month, int offset);
	
//判斷是否為閏年 
int isLeapYear(int year) {
	return (year%400==0) || ((year%4==0) && (year%100!=0));
}

//傳回這一天是星期幾 
int getWeekday(int year, int month, int day) {
	return getWeekday(year, month, day, 0);
}

//傳回這一天是星期幾 
int getWeekday(int year, int month, int day, int offset) {
	//12個月各月的天數 
	int days[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
	//如果是閏年，2月就多加1天變成29天 
	days[1] += isLeapYear(year);
	//計算這一天是一年中的第幾天 
	int d, i;
	d = day;
	for (i=0; i<month-1; i++) {
		d += days[i];
	}
	//根據公式去計算這一天是星期幾 
	year--;
	d += year + (year/4) - (year/100) + (year/400);
	d += offset + 7; //此處+7是避免d算出來是負值的情況
	d %= 7; //算出星期幾 
	return d;
}

//根據輸入的year, month以及offset印出月歷
int printMonthCalendar(int year, int month, int offset) {
	//12個月各月的天數 
	int days[] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
	//如果是閏年，2月就多加1天變成29天 
	days[1] += isLeapYear(year);
	//計算這個月第一天是星期幾 
	int weekday = getWeekday(year, month, 1, offset);
	//開始印出月歷 
	int i, count; 
	printf(" SUN MON TUE WED THU FRI SAT\n");
	//印出第一週的空白 
	for (i=0; i<weekday; i++) {
		printf("%4s", " ");
	}
	//印出每一天 
	for (i=1, count=weekday+1; i<=days[month-1]; i++, count++) {
		printf("%4d", i);
		//處理換行 
		if (count % 7 == 0) {
			printf("\n");
		}
	}
	//如果最後一天是星期六就不要再多印換行，以保持輸出的資料沒有多餘的空行 
	if ((count-1) %7 != 0) {
		printf("\n");
	}
	return 0;
} 

int main() {
	//輸入資料 
	int year, month, day, weekday;
	printf("輸入年月日(以空白分開): ");
	scanf("%d %d %d", &year, &month, &day);
	printf("輸入星期幾(0為星期日，1~6為星期一~六): ");
	scanf("%d", &weekday);
	//計算位移 
	int offset = weekday - getWeekday(year, month, day);
	
	//讓程式可以重複輸入資料 
	while (1) {
		printf("輸入年份和月份(輸入0 0以結束): ");
		scanf("%d %d", &year, &month);
		//輸入0 0就結束 
		if (!year & !month) {
			break;
		}
		//印出月歷 
		printMonthCalendar(year, month, offset);
	}
	return 0;
}
