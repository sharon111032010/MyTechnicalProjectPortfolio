#include <iostream>
#include "head_math.h" // 包含自定义头文件

int main() {
    using namespace std;

    double upper_base, lower_base, height;

    // 從鍵盤輸入梯形的資料
    cout << "請輸入梯形的上底、下底和高：";
    cin >> upper_base >> lower_base >> height;

    // 使用巨集計算梯形面積
    double area = TRADEZOID(upper_base, lower_base, height);

    // 輸出計算結果
    cout << "梯形面積為：" << area << endl;

    return 0;
}

