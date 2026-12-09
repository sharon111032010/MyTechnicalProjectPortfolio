/******************************************************************************

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

*******************************************************************************/
#include <stdio.h>

int main()
{
    int accounts[2][3] = {{1,2,3},{2,3,4}};
    int accountsSize=2;
    int accountsColSize=3;
    int max=accounts[0][0],sum=0 ;
    for (int i = 0 ; i<accountsSize;i++){
        for (int j=0;j<accountsColSize;j++){
            sum+=accounts[i][j];
            //return accounts[i][j];
            
            printf("%d \n ",sum);
        }
        //return sum;
        if(max<sum){
            max=sum;
            //printf("%d %d \n ",max ,sum);
        }
        sum=0;
    }
    printf("%d \n ",max);
    
    return 0;
}

