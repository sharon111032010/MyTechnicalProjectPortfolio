#include <iostream>

// 定義巨集常數 PI
#define PI 3.1415926

// 定義巨集函數 VOLUMN，用於計算球體積
#define VOLUMN(r) ((4.0 / 3.0) * PI * (r) * (r) * (r))

int main() {
    using namespace std;

    double radius;

    cout << "請輸入球的半徑：";
    cin >> radius;

    // 使用巨集函數計算球體積
    double volume = VOLUMN(radius);

    cout << "球體積為：" << volume << endl;

    return 0;
}

