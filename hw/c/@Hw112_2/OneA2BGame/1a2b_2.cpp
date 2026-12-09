#include <ncurses.h>
#include <string>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <algorithm>

// 生成随机的四位不重复的数字
std::string generateRandomNumber() {
    std::string number;
    while (number.size() < 4) {
        char digit = '0' + rand() % 10;
        if (number.find(digit) == std::string::npos) {
            number += digit;
        }
    }
    return number;
}

// 计算A和B的数量
std::pair<int, int> calculateAB(const std::string& guess, const std::string& answer) {
    int A = 0, B = 0;
    for (int i = 0; i < 4; ++i) {
        if (guess[i] == answer[i]) {
            ++A;
        } else if (answer.find(guess[i]) != std::string::npos) {
            ++B;
        }
    }
    return {A, B};
}

int main() {
    initscr();
    cbreak();
    noecho();
    curs_set(1);
    keypad(stdscr, TRUE);

    srand(time(0));
    std::string answer = generateRandomNumber();
    std::vector<std::string> guesses;

    int row = 0;
    while (true) {
        // 清屏并重新绘制所有猜测
        clear();
        mvprintw(0, 0, "1A2B Game");
        for (size_t i = 0; i < guesses.size(); ++i) {
            auto [A, B] = calculateAB(guesses[i], answer);
            mvprintw(i + 1, 0, "%s -> %dA%dB", guesses[i].c_str(), A, B);
        }
        mvprintw(row + 1, 0, "Enter your guess: ");
        refresh();

        // 获取用户输入
        char input[5];
        getnstr(input, 4);
        std::string guess(input);

        if (guess.size() == 4 && std::all_of(guess.begin(), guess.end(), ::isdigit)) {
            guesses.push_back(guess);
            auto [A, B] = calculateAB(guess, answer);
            if (A == 4) {
                clear();
                mvprintw(row + 2, 0, "Congratulations! You guessed the correct number: %s", answer.c_str());
                refresh();
                getch();
                break;
            }
            ++row;
        } else {
            mvprintw(row + 2, 0, "Invalid input, please enter a 4-digit number.");
            refresh();
            getch();  // 等待用户按键
        }
    }

    endwin();
    return 0;
}

