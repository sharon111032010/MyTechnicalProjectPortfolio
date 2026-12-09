#include <iostream>
#include <ctime>
#include <string>

// 根据输入的年、月、日计算星期几
std::string getDayOfWeek(int year, int month, int day) {
    std::tm timeStruct = {0};
    timeStruct.tm_year = year - 1900; // 年份从1900开始
    timeStruct.tm_mon = month - 1;    // 月份从0开始
    timeStruct.tm_mday = day;

    std::time_t time = std::mktime(&timeStruct);

    // 使用 strftime 获取星期几
    char dayOfWeek[10];
    std::strftime(dayOfWeek, sizeof(dayOfWeek), "%A", &timeStruct);
    return dayOfWeek;
}

int main() {
    char choice;
    do {
        int year, month, day;
        std::cout << "请输入日期（年 月 日，用空格分隔）: ";
        std::cin >> year >> month >> day;

        std::string dayOfWeek = getDayOfWeek(year, month, day);
        std::cout << "输入的日期是星期" << dayOfWeek << std::endl;

        std::cout << "是否继续？(y/n): ";
        std::cin >> choice;
    } while (choice != 'n');

    return 0;
}

