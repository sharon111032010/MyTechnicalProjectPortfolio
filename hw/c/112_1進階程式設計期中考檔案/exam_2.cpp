#include <stdio.h>
#include <stdlib.h>
// 1111032010_2 
int main (void){
    /*
     * guess a password
     * if input more than 3 time be end
     * */
	int ans=1,
		yourAns;
	printf("please input a password:"); 
	for (int i= 0 ; i<3;i++){
		scanf("%d",&yourAns); //input your ans 
		if (ans==yourAns){
			printf("login success\n");
			break;
		}else{
			printf("wrong password\n");
            // if time =3 =>end else => again
			if(i<2){
				printf("please input a password again:");
			}else{
		        printf("more than three time!\n");
            }
		}
	}
	system("pause");
	return 0 ;
}
