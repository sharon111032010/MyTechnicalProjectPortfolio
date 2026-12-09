#include <ncurses.h>
#include <locale.h>
#include <string>
#include <cstdlib>
#include <ctime>
#include <iostream>

// 生成一个不重复的四位数
std::string generateNumber() {
    std::string number;
    while (number.length() < 4) {
        char digit = '0' + rand() % 10;
        if (number.find(digit) == std::string::npos) {
            number += digit;
        }
    }
    return number;
}

// 计算A和B
std::pair<int, int> calculateAB(const std::string& guess, const std::string& answer) {
    int A = 0, B = 0;
    for (int i = 0; i < 4; ++i) {
        if (guess[i] == answer[i]) {
            ++A;
        } else if (answer.find(guess[i]) != std::string::npos) {
            ++B;
        }
    }
    return std::make_pair(A, B);
}

int main() {
    // 初始化 ncurses
    setlocale(LC_ALL, "");
    initscr();
    cbreak();
    noecho();
    curs_set(0);
    
    srand(time(0)); // 随机数种子
    std::string answer = generateNumber();

    mvprintw(0, 0, "欢迎来到1A2B游戏！");
    mvprintw(1, 0, "计算机已经生成了一个四位不重复的数字。");
    mvprintw(2, 0, "请输入你的猜测（四位不重复数字）：");
    
    char input[5];
    int row = 4;
    while (true) {
        mvprintw(row, 0, "你的猜测: ");
        echo();
        curs_set(1);
        getstr(input);
        noecho();
        curs_set(0);
        std::string guess(input);
        
        if (guess.length() != 4) {
            mvprintw(row + 1, 0, "输入错误，请输入四位不重复的数字！");
            ++row;
            continue;
        }

        std::pair<int, int> result = calculateAB(guess, answer);
        int A = result.first;
        int B = result.second;
        mvprintw(row + 1, 0, "%s -> %dA%dB", guess.c_str(), A, B);
        ++row;

        if (A == 4) {
            mvprintw(row + 1, 0, "恭喜你猜对了！");
            break;
        }
    }

    mvprintw(row + 2, 0, "按任意键退出...");
    refresh();
    getch();
    endwin(); // 结束 ncurses 模式
    return 0;
}

