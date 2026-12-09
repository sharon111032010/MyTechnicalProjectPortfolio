/*
 *請以do while迴圈寫階乘fact()函數，計算1!+2!+3!+...+n!
 */
#include <iostream>
using namespace std;
// 计算阶乘的函数
int factorial(int n) {
    int result = 1;
    for (int i = 1; i <= n; ++i) {
        result *= i;
    }
    return result;
}

// 计算1!+2!+3!+...+n!的函数
int fact(int n) {
    int i =1 ,r=0;
    do{
        r+=factorial(i);
        i++;
    }while(i<=n);
    return r;
}

int main() {
    int n;
    cout << "请输入一个整数 n：";
    cin >> n;
    int result = fact(n);
    cout << "1! + 2! + 3! + ... + " << n << "! = " << result << endl;

    return 0;
}

