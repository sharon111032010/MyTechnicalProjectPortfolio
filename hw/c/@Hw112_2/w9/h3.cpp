#include <iostream>
using namespace std;

class Caaa {
private:
    int total;
    int* ptr;

public:
    // 建構元
    Caaa(int num) : total(num), ptr(new int[num]) {
        for (int i = 0; i < total; ++i) {
            ptr[i] = i + 1;  // 設定陣列元素值為 1, 2, 3, ..., num
        }
    }

    // 拷貝建構元
    Caaa(const Caaa &obj) : total(obj.total), ptr(new int[obj.total]) {
        for (int i = 0; i < total; ++i) {
            ptr[i] = obj.ptr[i];
        }
        cout << "拷貝建構元被呼叫了" << endl;
    }

    // 解構元
    ~Caaa() {
        delete[] ptr;
        cout << "解構元被呼叫了" << endl;
    }

    // 顯示陣列元素值
    void show() const {
        for (int i = 0; i < total; ++i) {
            cout << "ptr[" << i << "] = " << ptr[i] << endl;
        }
    }
};

int main() {
    // 建立物件並初始化
    Caaa obj1(5);
    cout << "obj1 的陣列元素值：" << endl;
    obj1.show();

    // 呼叫拷貝建構元
    Caaa obj2 = obj1;
    cout << "obj2 的陣列元素值：" << endl;
    obj2.show();

    // 程式結束時自動呼叫解構元
    return 0;
}

