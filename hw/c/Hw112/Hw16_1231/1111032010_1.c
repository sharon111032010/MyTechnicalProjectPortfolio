#include <stdio.h>
#include <stdlib.h>

int main() {
    // 使用malloc分配3個double變數的記憶體空間
    double *numbers = (double *)malloc(3 * sizeof(double));

    if (numbers == NULL) {
        fprintf(stderr, "記憶體配置失敗\n");
        return 1;
    }

    // 透過for迴圈使用scanf函數輸入浮點數
    for (int i = 0; i < 3; ++i) {
        printf("請輸入第%d個浮點數：", i + 1);
        scanf("%lf", &numbers[i]);
    }

    // 計算總和與平均值
    double sum = 0;
    for (int i = 0; i < 3; ++i) {
        sum += numbers[i];
    }
    double average = sum / 3;

    // 顯示結果
    printf("\n輸入的浮點數：\n");
    for (int i = 0; i < 3; ++i) {
        printf("%.2lf ", numbers[i]);
    }

    printf("\n總和：%lf\n平均值：%lf\n", sum, average);

    // 釋放malloc分配的記憶體空間
    free(numbers);

    return 0;
}

