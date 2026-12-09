#include <iostream>
using namespace std;

class CRectangle {
private:
    int width;
    int height;

public:
    // 建構元：設定 width 和 height
    CRectangle(int w, int h) : width(w), height(h) {}

    // 預設建構元：設定 width 和 height 為 10
    CRectangle() : width(10), height(10) {}

    // 顯示 width 和 height
    void show() {
        cout << "Width: " << width << ", Height: " << height << endl;
    }
};

int main() {
    // 使用 (w, h) 建構元
    CRectangle rect1(20, 30);
    rect1.show(); // 輸出：Width: 20, Height: 30

    // 使用預設建構元
    CRectangle rect2;
    rect2.show(); // 輸出：Width: 10, Height: 10

    return 0;
}

