#include <iostream>
#include <cmath> // 为了使用 pow 函数
using namespace std;

// 函数原型
double calculateTotal(double p, double r, int n);

int main() {
    double principal, rate;
    int periods;
    
    cout << "请输入本金（p）：";
    cin >> principal;
    cout << "请输入月利率（r）：";
    cin >> rate;
    cout << "请输入存款期数（n）：";
    cin >> periods;

    double total = calculateTotal(principal, rate, periods);
    cout << "本利和为：" << total << endl;

    return 0;
}

double calculateTotal(double p, double r, int n) {
    return p * pow((1 + r), n);
}

