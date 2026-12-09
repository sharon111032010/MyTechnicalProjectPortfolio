/*試撰寫一程式，由鍵盤輸入一字串，並傳遞該字串到reverse()函數，將字串以前後顛倒的順序重新排列後，再於主程式中印出來。舉例來說，輸入的字串為"milk"，輸出即為"klim"。*/
#include <iostream>
#include <string>
using namespace std;
//string reverse(const s);
std::string reverse(const std::string& str);
int main (void){
    string str;
    cout<<"input string"<<endl;
    getline(cin, str);
    string reversedStr = reverse(str);
    cout<<reversedStr;
    return 0;
}
std::string reverse(const std::string& str) {
//string reverse(const s){
    std::string reversedStr;
    for (int i = str.length() - 1; i >= 0; --i) {
        reversedStr.push_back(str[i]);
    }
    return reversedStr;

}
