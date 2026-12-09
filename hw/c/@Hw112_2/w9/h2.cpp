// hw14_8, 拷貝建構元的練習
#include <iostream>   
#include <cstdlib>
using namespace std;

class Caaa {
private:
    int m, n;
public:
    // 建構元
    Caaa(int m1, int n1) : m(m1), n(n1) {}

    // 拷貝建構元
    Caaa(const Caaa &obj) : m(obj.m), n(obj.n) {
        cout << "拷貝建構元被呼叫了" << endl;
    }

    void show() {
        cout << "m=" << m << ", n=" << n << endl;
    }
};

int main(void) {
    Caaa obj1(10, 20);
    Caaa obj2 = obj1;

    obj1.show();
    obj2.show();

    //system("pause");
    return 0;
}

/*
 * (a) 試指出程式的哪一行會呼叫到預設的拷貝建構元？
程式中的第 17 行 Caaa obj2=obj1; 會呼叫到預設的拷貝建構元。

(b) 這個預設的拷貝建構元是否能正確的執行資料成員拷貝的動作？為什麼？
是的，預設的拷貝建構元能正確執行資料成員的拷貝動作。預設的拷貝建構元會對物件的每一個資料成員進行逐位元的拷貝（即淺層拷貝）。在這個例子中，類別 Caaa 的資料成員 m 和 n 都是基本資料型態（int），所以淺層拷貝是合適且正確的。

(c) 試改寫預設的拷貝建構元，使得當拷貝建構元被呼叫時，能印出 "拷貝建構元被呼叫了" 字串，且能正確的執行資料成員拷貝的動作。*/
