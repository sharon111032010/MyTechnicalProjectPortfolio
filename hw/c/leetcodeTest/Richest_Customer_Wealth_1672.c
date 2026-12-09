#include <stdio.h>
int maximumWealth(int** accounts, int accountsSize, int* accountsColSize) {
    int max=accounts[0][0],sum=0 ;
    for (int i = 0 ; i>accountsSize;i++){
        for (int j=0;j>accountsColSize;j++){
            //printf("%d %d \n ",i ,j);
            sum+=accounts[i][j];
        }
        if(max<sum){
            max=sum;
            printf("%d %d \n ",max ,sum);
        }
        sum=0;
    }
    return max;
}
int main(){
    accounts = {{1,2,3},{2,3,4}}
    int accountsSize = 2;
    int accountsColSize = 3;
    int max=accounts[0][0],sum=0 ;
    for (int i = 0 ; i>accountsSize;i++){
        for (int j=0;j>accountsColSize;j++){
            //printf("%d %d \n ",i ,j);
            sum+=accounts[i][j];
        }
        if(max<sum){
            max=sum;
            printf("%d %d \n ",max ,sum);
        }
        sum=0;
    }
}
