#include <iostream>
#include <cstdlib>
using namespace std;

class CTime {
private:
    int hour, min;
    float sec;

public:
    CTime(int h, int m, float s) : hour(h), min(m), sec(s) {}

    // 預設建構元
    CTime() : hour(0), min(0), sec(0.0) {}

    // 設定時間函數
    void set_time(int h, int m, float s) {
        hour = h;
        min = m;
        sec = s;
    }

    void show_time() {
        cout << hour << "hr " << min << "min " << sec << "sec" << endl;
    }

    // 多載小於運算子
    bool operator<(const CTime& t) const {
        if (hour < t.hour) return true;
        if (hour == t.hour && min < t.min) return true;
        if (hour == t.hour && min == t.min && sec < t.sec) return true;
        return false;
    }

    // 多載大於運算子
    bool operator>(const CTime& t) const {
        if (hour > t.hour) return true;
        if (hour == t.hour && min > t.min) return true;
        if (hour == t.hour && min == t.min && sec > t.sec) return true;
        return false;
    }

    // 多載加號運算子
    CTime operator+(const CTime& t) const {
        int newHour = hour + t.hour;
        int newMin = min + t.min;
        float newSec = sec + t.sec;

        // 處理秒的進位
        if (newSec >= 60) {
            newSec -= 60;
            newMin += 1;
        }

        // 處理分的進位
        if (newMin >= 60) {
            newMin -= 60;
            newHour += 1;
        }

        return CTime(newHour, newMin, newSec);
    }

    // 多載除號運算子
    CTime operator/(int divisor) const {
        if (divisor == 0) {
            throw invalid_argument("Division by zero is not allowed");
        }

        // 將所有時間轉換為秒
        float totalSeconds = hour * 3600 + min * 60 + sec;
        totalSeconds /= divisor;

        int newHour = static_cast<int>(totalSeconds / 3600);
        totalSeconds -= newHour * 3600;
        int newMin = static_cast<int>(totalSeconds / 60);
        float newSec = totalSeconds - newMin * 60;

        return CTime(newHour, newMin, newSec);
    }

    // 多載等號運算子
    CTime& operator=(const CTime& t) {
        if (this != &t) { // 防止自我賦值
            hour = t.hour;
            min = t.min;
            sec = t.sec;
        }
        return *this;
    }
};

int main(void) {
    CTime t1(4, 23, 56.3);
    CTime t2(5, 45, 30.3);
    CTime t3; // 使用預設建構元
    CTime t4; // 使用預設建構元

    t1.show_time();
    t2.show_time();

    // 設定 t3 和 t4 的時間
    t3.set_time(2, 30, 45.0);
    t4.set_time(1, 15, 20.0);

    t3.show_time();
    t4.show_time();

    // 比較 t1 和 t2 的大小
    if (t1 < t2) {
        cout << "t1 is less than t2" << endl;
    } else if (t1 > t2) {
        cout << "t1 is greater than t2" << endl;
    } else {
        cout << "t1 is equal to t2" << endl;
    }

    // 加法測試
    CTime t5 = t1 + t2;
    t5.show_time(); // 顯示 t5 的時間

    // 除法測試
    CTime t6 = t1 / 3;
    t6.show_time(); // 顯示 t6 的時間

    // 賦值運算子測試
    t3 = t2 = t1; // 連續賦值
    t3.show_time(); // 顯示 t3 的時間，應該與 t1 相同
    t2.show_time(); // 顯示 t2 的時間，應該與 t1 相同

    return 0;
}

