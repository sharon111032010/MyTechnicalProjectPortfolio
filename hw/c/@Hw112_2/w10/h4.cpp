#include <iostream>
#include <string>
using namespace std;

// 列舉型態表示星期
enum Weekday {
    Sunday = 1,
    Monday,
    Tuesday,
    Wednesday,
    Thursday,
    Friday,
    Saturday
};

int main() {
    int day;
    cout << "請輸入1~7的整數：";
    cin >> day;

    if (day >= Sunday && day <= Saturday) {
        switch (day) {
            case Sunday:
                cout << "星期日的英文是 Sunday" << endl;
                break;
            case Monday:
                cout << "星期一的英文是 Monday" << endl;
                break;
            case Tuesday:
                cout << "星期二的英文是 Tuesday" << endl;
                break;
            case Wednesday:
                cout << "星期三的英文是 Wednesday" << endl;
                break;
            case Thursday:
                cout << "星期四的英文是 Thursday" << endl;
                break;
            case Friday:
                cout << "星期五的英文是 Friday" << endl;
                break;
            case Saturday:
                cout << "星期六的英文是 Saturday" << endl;
                break;
        }
    } else {
        cout << "輸入的整數不在1~7之間" << endl;
    }

    return 0;
}

