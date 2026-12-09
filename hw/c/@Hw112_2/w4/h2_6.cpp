/*
 *使用for.While.Do While迴圈完成九九乘法。 */
#include <iostream>
#include <cstdlib>
using namespace std;
int main (){
    for (int i = 1;i<=9 ;i++){
        for ( int j = 1 ; j <=9;j++){
            cout<<i<<"*"<<j<<"="<<i*j<<" "; 
        }
        cout<<endl;
    }
    cout <<endl;
    int i = 1,j=1;
    while (i<=9){
        while (j<=9){
            cout<<i<<"*"<<j<<"="<<i*j<<" "; 
            j++;
        }
        j=1;
        i++;
        cout<<endl;
    }
    cout <<endl;
    i = 1;j=1;
    do{
        do{
            cout<<i<<"*"<<j<<"="<<i*j<<" "; 
            j++;
        }while(j<=9);
        j=1;
        i++;
        cout<<endl;
    }while(i<=9);
    return 0;
}
