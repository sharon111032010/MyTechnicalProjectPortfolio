#include <stdio.h>
#include <stdlib.h>

// 定義鏈結串列的節點結構
struct Node {
    int data;
    struct Node* next;
};

// 函數：插入節點到鏈結串列尾端
struct Node* insertNode(struct Node* head, int value) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    if (newNode == NULL) {
        printf("記憶體配置失敗\n");
        exit(1);
    }

    newNode->data = value;
    newNode->next = NULL;

    if (head == NULL) {
        return newNode;
    }

    struct Node* current = head;
    while (current->next != NULL) {
        current = current->next;
    }

    current->next = newNode;
    return head;
}

// 函數：列印鏈結串列的所有節點資料
void printList(struct Node* head) {
    printf("鏈結串列內容：");
    while (head != NULL) {
        printf(" %d", head->data);
        head = head->next;
    }
    printf("\n");
}

// 函數：釋放鏈結串列的所有節點記憶體
void freeList(struct Node* head) {
    struct Node* temp;
    while (head != NULL) {
        temp = head;
        head = head->next;
        free(temp);
    }
}

int main() {
    struct Node* head = NULL;
    int numNodes, value;

    // 輸入節點數量
    printf("輸入節點數量: ");
    scanf("%d", &numNodes);

    // 建立鏈結串列
    for (int i = 0; i < numNodes; ++i) {
        printf("輸入第 %d 個節點的資料: ", i + 1);
        scanf("%d", &value);
        head = insertNode(head, value);
    }

    // 列印鏈結串列
    printList(head);

    // 釋放鏈結串列記憶體
    freeList(head);

    return 0;
}

