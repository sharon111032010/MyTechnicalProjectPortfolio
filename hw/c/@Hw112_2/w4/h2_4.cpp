/*
 * 請輸入學生成績(score)，範圍限定0~100分，印出成績級距。
    80~100；A級
    60~79；B級
    0~59；C級
 */
#include <iostream>
#include <cstdlib>
using namespace std;
int main (){
    int s ;
    cout << "輸入score:";
    cin >> s;
    if (s>=80 && s<=100){
        cout << "A";
    }else if (s>=60 && s<=70){
        cout << "B";
    }else if (s>=0 && s<=59){
        cout << "C";
    }
    return 0;
}
