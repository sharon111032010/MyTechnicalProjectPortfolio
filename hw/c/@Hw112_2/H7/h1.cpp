#include <iostream>
#include <string>
using namespace std;

class Window {
private:
    char id;
    int width;
    int height;
    string title; // 新增的標題成員

public:
    // 建構函式
    Window(char i, int w, int h) : id(i), width(w), height(h) {}

    // 設定視窗標題
    void set_title(string t) {
        title = t;
    }

    // 顯示視窗標題
    void display() {
        cout << "Window ID: " << id << endl;
        cout << "Width: " << width << ", Height: " << height << endl;
        cout << "Title: " << title << endl;
    }
};

int main() {
    Window window('A', 800, 600);
    window.set_title("My Window");
    window.display();

    return 0;
}

