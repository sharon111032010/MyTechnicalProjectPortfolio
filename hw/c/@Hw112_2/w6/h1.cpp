#include <iostream>
using namespace std;
int gcd(int a, int b);
int main() {
    int a ,b ,g;
    cout << "請輸入整數 a：";
    cin >> a;
    cout << "請輸入整數 b：";
    cin >> b;
    g=gcd(a,b);
    cout << a<<b<<g ;
    return 0 ;
}

int gcd(int a, int b){
    int g ;
    if (b == 0) {
        return a;
    } else {
        return gcd(b, a % b);
    }
}
