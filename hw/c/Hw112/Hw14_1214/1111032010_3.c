/*
 *hw9-3

 

請以C語言撰寫一程式，修改prog11_7，宣告一個具有5個元素的結構陣列student，並於程式碼裡設定初值給陣列元素，並依下列的敘述進行程式設計：

(a)試撰寫一函數struct data best(struct data student[])，可接收結構陣列student，傳回值則為成績最高分的結構陣列元素。

(b)試撰寫一函數void failed(struct data student[])，可接收結構陣列student，並於函數裡列印出所有成績不及格之學生姓名與分數（60分為及格）。

(c)試撰寫一函數double average(struct data student[])，可接收結構陣列student，傳回值則為成績的平均值。

(d)試撰寫一函數void sort(struct data student[])，可接收結構陣列student，並於函數裡將陣列元素排列。分數越高者排列越前面。

請上傳 hw9-3-學號.c 和 執行結果圖 hw9-3-學號.jpg
*/
#include <stdio.h>
#include <string.h>

// 定義學生結構
struct data {
    char name[50];
    int score;
};

// 函數：找出成績最高分的結構陣列元素
struct data best(struct data student[]) {
    struct data maxStudent = student[0];
    for (int i = 1; i < 5; ++i) {
        if (student[i].score > maxStudent.score) {
            maxStudent = student[i];
        }
    }
    return maxStudent;
}

// 函數：列印所有成績不及格的學生姓名與分數
void failed(struct data student[]) {
    printf("成績不及格的學生姓名與分數：\n");
    for (int i = 0; i < 5; ++i) {
        if (student[i].score < 60) {
            printf("%s：%d\n", student[i].name, student[i].score);
        }
    }
}

// 函數：計算成績的平均值
double average(struct data student[]) {
    int totalScore = 0;
    for (int i = 0; i < 5; ++i) {
        totalScore += student[i].score;
    }
    return (double)totalScore / 5;
}

// 函數：將陣列元素按照分數排序
void sort(struct data student[]) {
    for (int i = 0; i < 5 - 1; ++i) {
        for (int j = 0; j < 5 - i - 1; ++j) {
            if (student[j].score < student[j + 1].score) {
                // 交換元素
                struct data temp = student[j];
                student[j] = student[j + 1];
                student[j + 1] = temp;
            }
        }
    }
}

int main() {
    // 宣告具有5個元素的學生結構陣列並設定初值
    struct data students[5] = {
        {"a1", 85},
        {"a2", 72},
        {"a3", 93},
        {"a4", 60},
        {"a5", 78}
    };

    // (a) 成績最高分的學生姓名與分數
    struct data highestScoreStudent = best(students);
    printf("最高分學生姓名：%s\n最高分數：%d\n", highestScoreStudent.name, highestScoreStudent.score);
    // (b) 所有成績不及格的學生姓名與分數
    failed(students);

    // (c) 成績的平均值
    double avgScore = average(students);
    printf("成績的平均值：%lf\n", avgScore);

    // (d) 將陣列元素按照分數排序
    sort(students);

    // 列印排序後的學生姓名與分數
    printf("\n排序後的學生姓名與分數：\n");
    for (int i = 0; i < 5; ++i) {
        printf("%s：%d\n", students[i].name, students[i].score);
    }

    return 0;
}

