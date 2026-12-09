/*試撰寫一do-while迴圈程式，輸入全班同學的成績並計算平均值，當成績為-1時即結束輸入。學生人數最多設定為6個。*/
#include <iostream>
using namespace std;
int main (void){
    int g,n=0,num=0;
    do{
        cout<<"輸入成績"<<endl;
        cin>>g;
        if(g==-1)
            break;
        num+=g;
        n++;
    }while(n<=6 );
    cout<<num/n;
    return 0;
}
