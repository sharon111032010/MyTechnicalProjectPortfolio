/*
 *請輸入身高(height)和體重(weight)，計算BMI=weight/(height)^2，
理想體重範圍18.5<=BMI<=24，印出"體重標準"weight standard
體重範圍BMI<18.5，印出"體重過輕"weight to low
體重範圍BMI>24，印出"體重過重"weight to high
    */
#include <iostream>
using namespace std;
int main (){
    int w;
    double h ,bmi ;
    cout << "輸入height：";
    cin >> h;
    cout << "輸入weight：";
    //fflush(stdout);
    cin >> w;
    bmi = w/(h/100*h/100);
    cout << "BMI為:"<<w/(h/100*h/100);
    if(bmi<18.5){
        cout<< "\nweight too low";
    }else if (bmi>24){
        cout<< "\nweight too high";
    }else{
        cout<< "\nweight too standard";
    }
    return 0 ;
}
