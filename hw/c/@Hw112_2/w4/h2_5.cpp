/*
 *請輸入整數N，
    若N值為奇數，計算1+3+5+...+N印出結果
    若N值為偶數，計算2+4+6+...+N印出結果 */
#include <iostream>
#include <cstdlib>
using namespace std;
int main (){
    int n;
    cout << "輸入n：";
    cin >>n;
    for (int i = n-2 ; i >=2;i-=2){
        n+=i;
    }
    if(n%2==1){
        n+=1;
    }
    cout<<n;
    return n;
}
