#include <iostream>
#include <string>
using namespace std;

int main() {
    string str;
    int a = 0, b = 0;

    cout << "請輸入一個字串：";
    getline(cin, str);

    // 計算偶數位和
    for (int i = 0; i < str.length(); i += 2) {
        a += static_cast<int>(str[i]) - '0';  // 轉換字符為整數
    }

    // 計算奇數位和
    for (int i = 1; i < str.length(); i += 2) {
        b += static_cast<int>(str[i]) - '0';  // 轉換字符為整數
    }

    // 輸出結果
    if (a > b) {
        cout << "差值：" << a - b << endl;
    } else {
        cout << "差值：" << b - a << endl;
    }

    return 0;
}

