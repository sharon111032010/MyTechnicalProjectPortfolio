#include <iostream>
using namespace std;

double calculateSemesterScore(double midtermScore, double finalScore, double dailyScore) {
    return (midtermScore * 0.3) + (finalScore * 0.3) + (dailyScore * 0.4);
}

int main() {
    double midtermScore, finalScore, dailyScore;

    // 輸入成績
    cout << "請輸入期中考成績：";
    cin >> midtermScore;

    cout << "請輸入期末考成績：";
    cin >> finalScore;

    cout << "請輸入平時成績：";
    cin >> dailyScore;

    double semesterScore = calculateSemesterScore(midtermScore, finalScore, dailyScore);
    cout << "學期成績：" << semesterScore << endl;

    return 0;
}


