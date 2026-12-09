#include <iostream>

// 函数原型
int sum(int n);
int factorial(int n);
using namespace std;

int main() {
    int n;
    cout << "请输入一个整数 n：";
    cin >> n;

    // 计算从1到n的累加和
    int sumResult = sum(n);
    cout << "1 + 2 + 3 + ... + " << n << " = " << sumResult << endl;

    // 计算n的阶乘
    int factorialResult = factorial(n);
    cout << n << "! = " << factorialResult << endl;

    return 0;
}

// 计算从1到n的累加和的递归函数
int sum(int n) {
    int r = 0;
    for (int i = 1; i<=n ;i++){
       r+=i; 
    }
    return r;
}

// 计算n的阶乘的递归函数
int factorial(int n) {
    int r = 1;
    for (int i = 1; i<=n ;i++){
        r*=i; 
        //cout <<"i"<< i<<endl ;
        //cout <<"r" << r<<endl ;
    }
    return r;
}

