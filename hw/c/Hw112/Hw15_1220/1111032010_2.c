/*
 *hw10-2

請以C語言撰寫，試依下列的步驟完成程式設計：
(a)試產生10個1~64之間的整數亂數，並將它寫入二進位檔 "rand.bin" 內。
(b)撰寫一程式讀取二進位檔rand.bin的內容，並找出這10個數值的最大值與平均值。

請上傳 hw10-2-學號.c 和 執行結果圖 hw10-2-學號.jpg 
 * */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

int main() {
    // (a) 生成10個1~64之間的整數亂數，並寫入二進位檔 "rand.bin"
    FILE *binaryFile = fopen("rand.bin", "wb");

    if (binaryFile == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    // 生成並寫入亂數
    srand(time(NULL));
    for (int i = 0; i < 10; ++i) {
        int randomNum = rand() % 64 + 1; // 生成1~64之間的亂數
        fwrite(&randomNum, sizeof(int), 1, binaryFile);
    }

    // 關閉二進位檔案
    fclose(binaryFile);

    printf("已生成並寫入亂數至 rand.bin\n");

    // (b) 讀取二進位檔 "rand.bin" 的內容並找出最大值與平均值
    binaryFile = fopen("rand.bin", "rb");

    if (binaryFile == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    int num, maxNum = 0, sum = 0, count = 0;

    // 讀取檔案內容並找出最大值與計算總和
    while (fread(&num, sizeof(int), 1, binaryFile) == 1) {
        sum += num;
        count++;

        // 找出最大值
        if (num > maxNum) {
            maxNum = num;
        }
    }

    // 關閉二進位檔案
    fclose(binaryFile);

    if (count > 0) {
        double average = (double)sum / count;
        printf("最大值：%d\n", maxNum);
        printf("平均值：%lf\n", average);
    } else {
        printf("檔案內容為空\n");
    }

    return 0;
}

