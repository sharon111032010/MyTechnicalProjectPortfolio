#include<stdio.h>
#include<stdlib.h>

int main(void) {
    int num, i, totalScore = 0;

    struct student {
        char name[10];
        int score;
    } *ptr;

    printf("Number of students: ");
    scanf("%d", &num);

    ptr = (struct student *)malloc(num * sizeof(struct student));

    for (i = 0; i < num; i++) {
        fflush(stdin);
        printf("Name for student %d: ", i + 1);
        gets((ptr + i)->name);
        printf("Score for student %d: ", i + 1);
        scanf("%d", &(ptr + i)->score);
        totalScore += (ptr + i)->score;
    }

    printf("\nStudent Information:\n");
    for (i = 0; i < num; i++)
        printf("%s: score=%d\n", (ptr + i)->name, (ptr + i)->score);

    double averageScore = (double)totalScore / num;
    printf("\nAverage Score: %lf\n", averageScore);

    free(ptr);

    system("pause");
    return 0;
}

