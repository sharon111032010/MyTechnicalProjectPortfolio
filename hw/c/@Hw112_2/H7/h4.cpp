#include <iostream>
using namespace std;

class CRect {
private:
    double weight;
    int width;
    int height;

public:
    // 建構函式
    CRect() : weight(0), width(0), height(0) {}

    // 設定重量
    void set(double wg) {
        weight = wg;
    }

    // 設定寬和高
    void set(int w, int h) {
        width = w;
        height = h;
    }

    // 設定重量、寬和高
    void set(double wg, int w, int h) {
        weight = wg;
        width = w;
        height = h;
    }

    // 顯示資料成員的值
    void show() {
        cout << "Weight: " << weight << endl;
        cout << "Width: " << width << endl;
        cout << "Height: " << height << endl;
    }
};

int main() {
    CRect rect;

    // 設定重量
    rect.set(10.5);
    rect.show();

    // 設定寬和高
    rect.set(3, 4);
    rect.show();

    // 設定重量、寬和高
    rect.set(7.2, 5, 6);
    rect.show();

    return 0;
}

