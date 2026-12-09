/*
 *hw10-1

請以C語言撰寫，試依下列的步驟完成程式設計：
(a)試產生10個1~64之間的整數亂數，並將它寫入純文字檔 "rand.txt" 內。
(b)撰寫一程式讀取純文字檔rand.txt的內容，並計算這10個數值的平均值。

請上傳 hw10-1-學號.c 和 執行結果圖 hw10-1-學號.jpg


 * */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    // (a) 生成10個1~64之間的整數亂數，並寫入 "rand.txt"
    FILE *file = fopen("rand.txt", "w");

    if (file == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    // 生成並寫入亂數
    srand(time(NULL));
    for (int i = 0; i < 10; ++i) {
        int randomNum = rand() % 64 + 1; // 生成1~64之間的亂數
        fprintf(file, "%d\n", randomNum);
    }

    // 關閉檔案
    fclose(file);

    printf("已生成並寫入亂數至 rand.txt\n");

    // (b) 讀取 "rand.txt" 的內容並計算平均值
    file = fopen("rand.txt", "r");

    if (file == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    int num, sum = 0, count = 0;

    // 讀取檔案內容並計算平均值
    while (fscanf(file, "%d", &num) == 1) {
        sum += num;
        count++;
    }

    // 關閉檔案
    fclose(file);

    if (count > 0) {
        double average = (double)sum / count;
        printf("讀取並計算的平均值：%lf\n", average);
    } else {
        printf("檔案內容為空\n");
    }

    return 0;
}

