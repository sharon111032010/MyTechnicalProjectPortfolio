#include <iostream>
#include <string>
using namespace std;

enum Gender {
    Female,
    Male
};

struct Personnel {
    string name;
    string ID;
    Gender gender;
    string typingSpeed; // 中文打字速度（女性）
    bool militaryService; // 是否役畢（男性）

    Personnel(string n, string id, Gender g) : name(n), ID(id), gender(g) {}
};

int main() {
    Personnel person1("Alice", "A123456789", Female);
    person1.typingSpeed = "60 字/分";
    cout << "姓名：" << person1.name << endl;
    cout << "人事代號：" << person1.ID << endl;
    cout << "性別：" << (person1.gender == Female ? "女性" : "男性") << endl;
    if (person1.gender == Female) {
        cout << "中文打字速度：" << person1.typingSpeed << endl;
    }

    Personnel person2("Bob", "B987654321", Male);
    person2.militaryService = true;
    cout << "\n姓名：" << person2.name << endl;
    cout << "人事代號：" << person2.ID << endl;
    cout << "性別：" << (person2.gender == Female ? "女性" : "男性") << endl;
    if (person2.gender == Male) {
        cout << "是否役畢：" << (person2.militaryService ? "是" : "否") << endl;
    }

    return 0;
}

