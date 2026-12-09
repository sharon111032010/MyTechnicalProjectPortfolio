#include <iostream>

// 函数原型 (Function prototypes)
double trapezoid(int upper, int base, int height);
double trapezoid(double upper, double base, double height);

int main() {
    using namespace std;
    int upper_int, base_int, height_int;
    double upper_double, base_double, height_double;

    cout << "請輸入整數型梯形的上底、下底和高：";
    cin >> upper_int >> base_int >> height_int;

    cout << "Integer trapezoid area is: " << trapezoid(upper_int, base_int, height_int) << endl;

    cout << "請輸入浮點型梯形的上底、下底和高：";
    cin >> upper_double >> base_double >> height_double;

    cout << "Float trapezoid area is: " << trapezoid(upper_double, base_double, height_double) << endl;

    return 0;
}

// 计算梯形面积的函数（使用int类型参数）
// Function to calculate the area of trapezoid (with integer type parameters)
double trapezoid(int upper, int base, int height) {
    return static_cast<double>(upper + base) * height / 2.0;
}

// 计算梯形面积的函数（使用double类型参数）
// Function to calculate the area of trapezoid (with double type parameters)
double trapezoid(double upper, double base, double height) {
    return (upper + base) * height / 2.0;
}

