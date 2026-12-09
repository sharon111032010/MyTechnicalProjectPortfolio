/*
 *hw10-3

請以C語言撰寫，試依下列的步驟完成程式設計：
(a)修改prog12_8，試建立3個struct data型態之物件陣列student，並將它寫入二進位檔 "student.bin" 內。
(b)撰寫一程式讀取 (a) 中所建立之二進位檔的內容，並將結果顯示在螢幕上。

請上傳 hw10-3-學號.c 和 執行結果圖 hw10-3-學號.jpg
*/
#include <stdio.h>
#include <stdlib.h>

// 定義結構
struct data {
    char name[50];
    int score;
};

int main() {
    // (a) 建立3個struct data型態之物件陣列student，並寫入二進位檔 "student.bin"
    struct data students[3] = {
        {"John", 85},
        {"Alice", 72},
        {"Bob", 93}
    };

    FILE *binaryFileWrite = fopen("student.bin", "wb");

    if (binaryFileWrite == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    // 寫入二進位檔案
    fwrite(students, sizeof(struct data), 3, binaryFileWrite);

    // 關閉二進位檔案
    fclose(binaryFileWrite);

    printf("已建立並寫入學生資料至 student.bin\n");

    // (b) 讀取二進位檔 "student.bin" 的內容並顯示在螢幕上
    struct data readStudents[3];

    FILE *binaryFileRead = fopen("student.bin", "rb");

    if (binaryFileRead == NULL) {
        fprintf(stderr, "無法開啟檔案\n");
        return 1;
    }

    // 讀取二進位檔案
    fread(readStudents, sizeof(struct data), 3, binaryFileRead);

    // 關閉二進位檔案
    fclose(binaryFileRead);

    // 顯示結果
    printf("\n讀取二進位檔案內容：\n");
    for (int i = 0; i < 3; ++i) {
        printf("姓名：%s, 分數：%d\n", readStudents[i].name, readStudents[i].score);
    }

    return 0;
}

