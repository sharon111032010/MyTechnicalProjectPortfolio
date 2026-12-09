#include <iostream>
using namespace std;

class CBox {
private:
    int length;
    int width;
    int height;

public:
    // 建構函式
    CBox(int l, int w, int h) : length(l), width(w), height(h) {}

    // 計算體積
    int volume() {
        return length * width * height;
    }

    // 計算表面積
    int surfaceArea() {
        return 2 * (length * width + length * height + width * height);
    }
};

int main() {
    // 創建一個 CBox 物件
    CBox box(3, 4, 5);

    // 計算並輸出體積
    cout << "Volume: " << box.volume() << endl;

    // 計算並輸出表面積
    cout << "Surface Area: " << box.surfaceArea() << endl;

    return 0;
}

