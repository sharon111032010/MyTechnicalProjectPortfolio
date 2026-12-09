#include <iostream>
using namespace std;
bool isPrime (int);
int main (void){

    int number;
    cout << "请输入一个整数：";
    cin >> number;

    if (isPrime(number)) {
        cout << number << " 是质数。" << endl;
    } else {
        cout << number << " 不是质数。" << endl;
    }

    return 0;
}
bool isPrime(int n ){
    //chat gpt 說的 
    if(n<=1){
        return false;
    }
    for (int i=2 ; i<n ;i++){
        if(n%i!=0){
        }else{
            return false;
        }
    }
    return true;
}
