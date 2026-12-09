/*
 * hw9-2

請以C語言撰寫，宣告一個具有5個元素的結構陣列student，結構陣列元素之設值改成可由鍵盤輸入，然後撰寫相關的程式碼來下列各項：

(a)    成績最高分的學生姓名與分數。

(b)    所有成績不及格的學生姓名與分數（60分為及格）。

(c)    成績的平均值。

請上傳 hw9-2-學號.c 和 執行結果圖 hw9-2-學號.jpg
*/
#include <stdio.h>
#include <string.h>

// 定義學生結構
struct Student {
    char name[50];
    int score;
};

int main() {
    // 宣告具有5個元素的學生結構陣列
    struct Student students[5];

    // 輸入學生資料
    for (int i = 0; i < 5; ++i) {
        printf("輸入第%d位學生姓名：", i + 1);
        scanf("%s", students[i].name);

        printf("輸入第%d位學生分數：", i + 1);
        scanf("%d", &students[i].score);
    }

    // (a) 成績最高分的學生姓名與分數
    int maxScoreIndex = 0;
    for (int i = 1; i < 5; ++i) {
        if (students[i].score > students[maxScoreIndex].score) {
            maxScoreIndex = i;
        }
    }
    printf("\n最高分學生姓名：%s\n最高分數：%d\n", students[maxScoreIndex].name, students[maxScoreIndex].score);

    // (b) 所有成績不及格的學生姓名與分數
    printf("\n成績不及格的學生姓名與分數：\n");
    for (int i = 0; i < 5; ++i) {
        if (students[i].score < 60) {
            printf("%s：%d\n", students[i].name, students[i].score);
        }
    }

    // (c) 成績的平均值
    int totalScore = 0;
    for (int i = 0; i < 5; ++i) {
        totalScore += students[i].score;
    }
    double averageScore = (double)totalScore / 5;
    printf("\n成績的平均值：%lf\n", averageScore);

    return 0;
}

