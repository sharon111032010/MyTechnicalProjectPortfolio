#include <iostream>
using namespace std;
// 函數原型（function prototype）
int power(int x, int n);

int main() {
    double x;
    int n;
    cout << "請輸入整數 x：";
    cin >> x;
    cout << "請輸入整數 n：";
    cin >> n;
    int result = power(x, n);
    cout << x << " 的 " << n << " 次方結果為：" << result << endl;
    return 0;
}

// 定義計算 x 的 n 次方的函數
int power(int x, int n) {
    double result = 1.0;
        for (int i = 0; i < n; ++i) {
        result *= x;
        }
    return result;
}

