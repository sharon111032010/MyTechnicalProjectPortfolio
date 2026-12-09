// hw14_3, 建構元與解構元的練習
#include <iostream>   
#include <cstdlib>
using namespace std;

class Caaa {
public:
    // 建構元
    Caaa() {
        cout << "constructor called" << endl;
    }
    
    // 解構元
    ~Caaa() {
        cout << "destructor called" << endl;
    }
};

// 主程式
int main(void) {
    Caaa obj;   // 建立obj物件
    
    //system("pause");
    return 0;
}

