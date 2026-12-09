/*
 *試撰寫一程式，宣告一陣列來存放12個月份的英文名稱，由使用者輸入1~12任意一個整數，印出相對應的月份。例如輸入5，即印出5月份的英文名稱May。 */
#include <iostream>
#include <string>
using namespace std;
int main (void){
    string months[] = {"January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"};
    int num;
    cout<<"input num 1~12";
    cin>>num;
    cout<<months[num-1]<<endl;
    return 0;
}
