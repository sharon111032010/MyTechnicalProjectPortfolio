#include <iostream>
#include <string>
using namespace std;
int main (){
	//1111032010
	int inNum;
	(cin >>inNum).get();
	cout <<inNum;
	string str[inNum];
	for(int i = 0 ;i<inNum;i++){
		for(int i = 0 ;i<4;i++){
		(cin>>str[i]).get();
//		cout<<stt[i];
	}
	}
	
	//�Ʀr�Ҥ��_�� 
//	int num;
//	cin>>num;
//	string str[num],outputStr="";
//	//���� 
//	for(int i = 0 ;i<=num;i++){
//		cin>>str[i];
//	}
	int inNum=4;
	string str [inNum]={"1 1 0 1",
					"1 0 0 0",
					"0 1 1 1",
					"1 1 0 1"};
	string outputStr="";
	//�P�_ 
	for(int i = 0 ;i<4;i++){
		if(str[i]=="0 1 0 1"){
			outputStr+="A";
		}else if(str[i]=="0 1 1 1") {
			outputStr+="B";
		}else if(str[i]=="0 0 1 0") {
			outputStr+="C";
		}else if(str[i]=="1 1 0 1") {
			outputStr+="D";
		}else if(str[i]=="1 0 0 0") {
			outputStr+="E";
		}else if(str[i]=="1 1 0 0") {
			outputStr+="F";
		}
				}

	cout<<outputStr;
	return 0;
}
int f (int n ){
	int fac= 1 ;
	if(n>0){
		fac=n*f(n-1);
	}
	
	return fac;
}
