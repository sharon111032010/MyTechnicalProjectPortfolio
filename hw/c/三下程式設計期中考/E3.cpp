#include <iostream>
#include <string>
using namespace std;
int main (){
	//1111032010 
	string str;
	int a=0,b=0 ;
	string temp="";
	getline(cin,str);
	//cout<<str;
	//��Ʀ�ƩM 
	for(int i = 0 ;i<str.length();i+=2){
		temp=str[i];
		a+=(int)temp;
//		cout<<str[i]<<" "<<endl;

	}
	cout<<endl;
	//���Ʀ�ƩM 
	for(int i = 1 ;i<=str.length();i+=2){
		temp=str[i];
		b+=(int)temp;
//		cout<<str[i]<<" "<<endl;
	}
	//�۴� 
	if(a>b){
		cout<<a-b;
	}else{
		cout<<b-a;
	}	

} 
