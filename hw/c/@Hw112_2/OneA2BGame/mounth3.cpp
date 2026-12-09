#include <iostream>
#include <ctime>
#include <string>

// 获取输入日期的星期几
std::string getDayOfWeek(int year, int month, int day) {
    std::tm timeStruct = {0};
    timeStruct.tm_year = year - 1900; // 年份从1900开始
    timeStruct.tm_mon = month - 1;    // 月份从0开始
    timeStruct.tm_mday = day;

    // 使用 std::mktime 将时间转换为本地时间
    std::mktime(&timeStruct);

    // 获取星期几的数字表示
    int dayOfWeekNum = timeStruct.tm_wday;

    // 转换数字表示为星期几的字符串
    const char* dayOfWeekStr[] = {"Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"};
    return std::string(dayOfWeekStr[dayOfWeekNum]);
}

int main() {
    int year = 113;  // 以113年6月4日为例
    int month = 6;
    int day = 4;

    std::string dayOfWeek = getDayOfWeek(year, month, day);
    std::cout << year << "年" << month << "月" << day << "日是星期" << dayOfWeek << std::endl;

    return 0;
}

