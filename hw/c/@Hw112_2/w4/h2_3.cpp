/*
 *請輸入月份(month)，判斷並印出(3~5月春季.6~8月夏季.9-11月秋季.12~2月冬季)
 */
#include <iostream>
#include <cstdlib>
using namespace std;
int main (){
    int m ;
    cout << "輸入month";
    cin >> m;
    if (m == 3 || m==4 || m==5){
        cout << "春";
    }else if (m==6 || m==7 || m==8){
        cout << "夏";
    }else if (m==9 || m==10 || m==11){
        cout << "秋";
    }else if (m==12 || m==1 || m==2){
        cout << "冬";
    }
    switch (m){
        case 12:
            cout << "冬";
            break;
        case 1:
            cout << "冬";
            break;
        case 2:
            cout << "冬";
            break;
        case 3:
            cout << "春";
            break;
        case 4:
            cout << "春";
            break;
        case 5:
            cout << "春";
            break;
        case 6:
            cout << "夏";
            break;
        case 7:
            cout << "夏";
            break;
        case 8 :
            cout << "夏";
            break;
        case 9:
            cout << "秋";
            break;
        case 10:
            cout << "秋";
            break;
        case 11:
            cout << "秋";
            break;
    }
    return 0;
}
