#include <iostream>
#include <cstdlib>
using namespace std;
int main (){
    char i ;
    cout<<" output i";
    cin>>i;
    if(i>=65 &&i<=90){
        cout<<(char)(i+32)<<endl;
    }else{
        cout<<(char)(i-32)<<endl;
    }
    return 0;
}
