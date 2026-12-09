#include <iostream>

// 函数原型
double triangle(int base = 2, int height = 1);

int main() {
    using namespace std;

    // 调用 triangle() 函数，并打印默认值
    cout << "Triangle area with default values (base = 2, height = 1): " << triangle() << endl;

    // 调用 triangle() 函数，并传入参数
    cout << "Triangle area with base = 10, height = 1: " << triangle(10) << endl;

    // 调用 triangle() 函数，并传入不同的参数
    cout << "Triangle area with base = 12, height = 3: " << triangle(12, 3) << endl;

    return 0;
}

// 计算三角形面积的函数
double triangle(int base, int height) {
    std::cout << "Base: " << base << ", Height: " << height << std::endl;
    return 0.5 * base * height;
}

