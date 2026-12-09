/*請宣告一個3x3x3的三維陣列，請輸入三維陣列設定初值，再將其元素值印出並計算總和。
*/
#include <iostream>
using namespace std;
int main(){
    int arr[3][3][3]={{{1,1,1},{2,2,2},{3,3,3}},
                   {{4,4,4},{5,5,5},{6,6,6}},
                   {{7,7,7},{8,8,8},{9,9,9}}};

    int num=0;
    for(int i = 0 ;i<3;i++){
        for(int j = 0 ;j<3;j++){
            for(int k = 0 ;k<3;k++){
                num+=arr[i][j][k];
                cout<<arr[i][j][k]<<" ";
            }
            cout<<endl;
        }
        cout<<endl;
    }
    cout<<num;
      
    return 0;
}
