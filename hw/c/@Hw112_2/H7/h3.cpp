#include <iostream>
using namespace std;

class Calculator {
public:
    // 加法函數
    int add(int a, int b) {
        return a + b;
    }

    // 減法函數
    int sub(int a, int b) {
        return a - b;
    }

    // 乘法函數
    int mul(int a, int b) {
        return a * b;
    }

    // 除法函數
    double div(double a, double b) {
        if (b == 0) {
            cout << "Error: Division by zero!" << endl;
            return 0; // 或者可以返回一個特定的值，如NaN（非數）
        }
        return a / b;
    }
};

int main() {
    Calculator calc;

    // 加法測試
    cout << "Addition: " << calc.add(10, 5) << endl;

    // 減法測試
    cout << "Subtraction: " << calc.sub(10, 5) << endl;

    // 乘法測試
    cout << "Multiplication: " << calc.mul(10, 5) << endl;

    // 除法測試
    cout << "Division: " << calc.div(10.0, 5.0) << endl;

    return 0;
}

