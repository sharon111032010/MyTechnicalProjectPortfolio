#include <iostream>
#include <string>
using namespace std;
int main (){
	//1111032010
	//宣告變數 
	int a,b,n;
	//取值 
	(cin>>a).get();
	(cin>>b).get();
	(cin>>n).get();	
	//cout<<"a="<<a<<"b="<<b<<"n="<<n;
	//判斷條件  
	if(a==0&&b==0&&n==0){
		cout<<"AND\nOR\nXOR";
	}else if (a==0 &&b==0 &&n>=1){
		cout<<"IMPOSSIBLE";
	}else if (a==0&&b>=1&&n==0){
		cout<<"AND";
	}else if (a==0&&b>=1&&n>=1){
		cout<<"OR\nXOR";
	}else if (a>=1&&b==0&&n==0){		
		cout<<"AND";
	}else if (a>=1&&b==0&&n>=1){
		cout<<"OR\nXOR";	
	}else if (a>=1&&b>=1&&n==0){
		cout<<"XOR";
	}else if (a>=1&&b>=1&&n>=1){
		cout<<"AND\nOR";		
	}
	return 0;
}
