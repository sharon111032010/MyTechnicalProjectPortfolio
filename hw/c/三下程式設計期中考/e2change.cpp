#include <iostream>
#include <string>
using namespace std;

int main() {
    int a, b, n;

    cout << "請輸入三個整數（以空格分隔）：";
    cin >> a >> b >> n;

    if (a == 0 && b == 0 && n == 0) {
        cout << "AND\nOR\nXOR";
    } else if (a == 0 && b == 0 && n >= 1) {
        cout << "IMPOSSIBLE";
    } else if (a == 0 && b >= 1 && n == 0) {
        cout << "AND";
    } else if (a == 0 && b >= 1 && n >= 1) {
        cout << "OR\nXOR";
    } else if (a >= 1 && b == 0 && n == 0) {
        cout << "AND";
    } else if (a >= 1 && b == 0 && n >= 1) {
        cout << "OR\nXOR";
    } else if (a >= 1 && b >= 1 && n == 0) {
        cout << "AND\nOR";
    } else if (a >= 1 && b >= 1 && n >= 1) {
        cout << "XOR";
    }

    return 0;
}

