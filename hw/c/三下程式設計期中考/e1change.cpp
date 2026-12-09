#include <iostream>
#include <string>
using namespace std;
//1111032010
int main() {
    int inNum;
    cin >> inNum;
    cin.get();  // 用於吸收換行符

    string str[inNum];
    for (int i = 0; i < inNum; i++) {
        getline(cin, str[i]);
    }
    string outputStr = "";
    for (int i = 0; i < inNum; i++) {
        if (str[i] == "0 1 0 1") {
            outputStr += "A";
        } else if (str[i] == "0 1 1 1") {
            outputStr += "B";
        } else if (str[i] == "0 0 1 0") {
            outputStr += "C";
        } else if (str[i] == "1 1 0 1") {
            outputStr += "D";
        } else if (str[i] == "1 0 0 0") {
            outputStr += "E";
        } else if (str[i] == "1 1 0 0") {
            outputStr += "F";
        }
    }

    cout << outputStr << endl;

    return 0;
}

