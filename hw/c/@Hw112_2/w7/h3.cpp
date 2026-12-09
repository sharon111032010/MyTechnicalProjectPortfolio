/*試撰寫一程式，將一維陣列當成引數傳遞到count()函數中，計算陣列中的奇數及偶數的個數，請在呼叫count()函數前，先將陣列的內容印出。*/
#include <iostream>
using namespace std;
void count(int a[],int size);
int main (void){
    int arr[] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    count(arr,10);
    return 0;
}
void count(int a[],int size){
    int odd=0;
    int even=0;
    for(int i =0;i<size;i++){
        if(a[i]%2==0){
            even+=1;
        }else{
            odd+=1;    
        }
    }
    cout<<"單數 "<<odd<<endl;
    cout<<"雙數 "<<even<<endl;
    
}


