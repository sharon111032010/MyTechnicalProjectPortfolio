#include <iostream>
#include <ncurses.h>
#include <unistd.h>
#include <string>
using namespace std;

typedef struct Frame {
    int x1, y1, x2, y2;
} Frame;

void SetPos(int x, int y) {
    move(y, x);
}

void HideCursor() {
    curs_set(0);
}

void drawRow(int m, int n1, int n2, char ch) {
    for (int i = n1; i <= n2; i++) {
        SetPos(i, m);
        addch(ch);
    }
}

void drawFrame(int x1, int y1, int x2, int y2, char row, char col) {
    drawRow(y1, x1 + 1, x2 - 1, row);
    drawRow(y2, x1 + 1, x2 - 1, row);
    for (int y = y1 + 1; y < y2; y++) {
        SetPos(x1, y);
        addch(col);
        SetPos(x2, y);
        addch(col);
    }
}

void drawPlaying() {
    drawFrame(0, 0, 48, 24, '=', '|');
    drawFrame(49, 0, 79, 4, '-', '|');
    drawFrame(49, 4, 79, 9, '-', '|');
    drawFrame(49, 9, 79, 20, '-', '|');
    drawFrame(49, 20, 79, 24, '-', '|');
    SetPos(52, 6);
    printw("得分：");
    SetPos(52, 7);
    printw("称号：");
    SetPos(52, 10);
    printw("操作方式：");
    SetPos(52, 12);
    printw("  a,s,d,w 控制战机移动。");
    SetPos(52, 14);
    printw("  p 暂停游戏。");
    SetPos(52, 16);
    printw("  e 退出游戏。");
}

int random(int a, int b) {
    return (rand() % (b - a)) + a;
}

bool judgeCoordInFrame(Frame frame, int x, int y) {
    return x >= frame.x1 && x <= frame.x2 && y >= frame.y1 && y <= frame.y2;
}

void printCoord(int x, int y) {
    printw("( %d , %d )", x, y);
}

int drawMenu() {
    SetPos(30, 1);
    printw("飛機大戰");
    drawRow(3, 0, 79, '-');
    drawRow(5, 0, 79, '-');
    SetPos(28, 4);
    printw("w 和 s 选择， k 确定");
    SetPos(15, 11);
    printw("1. Easy Mode");
    SetPos(15, 13);
    printw("2. Hard Mode");
    drawRow(20, 0, 79, '-');
    drawRow(22, 0, 79, '-');
    SetPos(47, 11);
    printw("敌人属性：");
    SetPos(51, 13);
    printw("有着较慢的移动速度。");
    SetPos(24, 21);
    int j = 11;
    SetPos(12, j);
    printw(">>");

    while (1) {
        char x = getch();
        switch (x) {
            case 'w':
                if (j == 13) {
                    SetPos(12, j);
                    printw("  ");
                    j = 11;
                    SetPos(12, j);
                    printw(">>");
                    SetPos(51, 13);
                    printw("                       ");
                    SetPos(47, 11);
                    printw("敌人属性：");
                    SetPos(51, 13);
                    printw("有着较慢的移动速度。");
                }
                break;
            case 's':
                if (j == 11) {
                    SetPos(12, j);
                    printw("  ");
                    j = 13;
                    SetPos(12, j);
                    printw(">>");
                    SetPos(51, 13);
                    printw("                       ");
                    SetPos(47, 11);
                    printw("敌人属性：");
                    SetPos(51, 13);
                    printw("移动速度较快。");
                }
                break;
            case 'k':
                if (j == 11) return 1;
                else return 2;
        }
    }
}

class Game {
public:
    int position[10][2]; //飞机坐标数组
    int bullet[10][2]; //子弹
    Frame enemy[8];  //敌方飞机随机个数
    int score;  //得分
    int rank;   //评级
    int rankf;
    string title;
    int flag_rank;

    Game();

    void initPlane();
    void initBullet();
    void initEnemy();
    void planeMove(char);
    void bulletMove();
    void enemyMove();
    void drawPlane();
    void drawPlaneToNull();
    void drawBullet();
    void drawBulletToNull();
    void drawEnemy();
    void drawEnemyToNull();
    void drawThisBulletToNull(int, int);
    void drawThisEnemyToNull(Frame);
    void Pause();
    void Playing();
    void judgePlane();
    void judgeEnemy();
    void Shoot();
    void GameOver();
    void printScore();
};

Game::Game() {
    initPlane();
    initBullet();
    initEnemy();
    score = 0;
    rank = 25;
    rankf = 0;
    flag_rank = 0;
}

void Game::initPlane() {
    position[0][0] = position[6][0] = 39;
    position[0][1] = position[6][1] = 22;
    position[1][0] = 37;
    position[1][1] = 22;
    position[2][0] = position[5][0] = position[8][0] = 38;
    position[2][1] = position[5][1] = position[8][1] = 22;
    position[3][0] = position[7][0] = position[9][0] = 40;
    position[3][1] = position[7][1] = position[9][1] = 22;
    position[4][0] = 41;
    position[4][1] = 22;
    for (int i = 5; i <= 7; i++) {
        position[i][1] = 21;
    }
    position[8][1] = 23;
    position[9][1] = 23;
}

void Game::drawPlane() {
    for (int i = 0; i < 10; i++) {
        SetPos(position[i][0], position[i][1]);
        if (i == 0 || i == 8 || i == 9) printw("*");
        else if (i == 5) printw("/");
        else if (i == 6) printw("=");
        else if (i == 7) printw("\\");
        else if (i == 1 || i == 2) printw("<");
        else if (i == 3 || i == 4) printw(">");
    }
}

void Game::drawPlaneToNull() {
    for (int i = 0; i < 10; i++) {
        SetPos(position[i][0], position[i][1]);
        printw(" ");
    }
}

void Game::initBullet() {
    for (int i = 0; i < 10; i++) {
        bullet[i][1] = 30;
    }
}

void Game::drawBullet() {
    for (int i = 0; i < 10; i++) {
        if (bullet[i][1] != 30) {
            SetPos(bullet[i][0], bullet[i][1]);
            printw("^");
        }
    }
}

void Game::drawBulletToNull() {
    for (int i = 0; i < 10; i++) {
        if (bullet[i][1] != 30) {
            SetPos(bullet[i][0], bullet[i][1] + 1);
            printw(" ");
        }
    }
}

void Game::drawThisBulletToNull(int x, int y) {
    SetPos(x, y);
    printw(" ");
}

void Game::initEnemy() {
    for (int i = 0; i < 8; i++) {
        enemy[i].x1 = enemy[i].x2 = 0;
    }
}

void Game::drawEnemy() {
    for (int i = 0; i < 8; i++) {
        if (enemy[i].x1 != 0) {
            SetPos(enemy[i].x1, enemy[i].y1);
            printw("|");
            SetPos(enemy[i].x2, enemy[i].y1);
            printw("|");
            SetPos(enemy[i].x1, enemy[i].y2);
            printw("|");
            SetPos(enemy[i].x2, enemy[i].y2);
            printw("|");
            drawRow(enemy[i].y1, enemy[i].x1 + 1, enemy[i].x2 - 1, '-');
            drawRow(enemy[i].y2, enemy[i].x1 + 1, enemy[i].x2 - 1, '-');
            for (int y = enemy[i].y1 + 1; y < enemy[i].y2; y++) {
                SetPos(enemy[i].x1, y);
                printw("|");
                SetPos(enemy[i].x2, y);
                printw("|");
            }
        }
    }
}

void Game::drawEnemyToNull() {
    for (int i = 0; i < 8; i++) {
        if (enemy[i].x1 != 0) {
            SetPos(enemy[i].x1, enemy[i].y1);
            printw(" ");
            SetPos(enemy[i].x2, enemy[i].y1);
            printw(" ");
            SetPos(enemy[i].x1, enemy[i].y2);
            printw(" ");
            SetPos(enemy[i].x2, enemy[i].y2);
            printw(" ");
            for (int x = enemy[i].x1 + 1; x < enemy[i].x2; x++) {
                SetPos(x, enemy[i].y1);
                printw(" ");
                SetPos(x, enemy[i].y2);
                printw(" ");
            }
            for (int y = enemy[i].y1 + 1; y < enemy[i].y2; y++) {
                SetPos(enemy[i].x1, y);
                printw(" ");
                SetPos(enemy[i].x2, y);
                printw(" ");
            }
        }
    }
}

void Game::drawThisEnemyToNull(Frame frame) {
    SetPos(frame.x1, frame.y1);
    printw(" ");
    SetPos(frame.x2, frame.y1);
    printw(" ");
    SetPos(frame.x1, frame.y2);
    printw(" ");
    SetPos(frame.x2, frame.y2);
    printw(" ");
    for (int x = frame.x1 + 1; x < frame.x2; x++) {
        SetPos(x, frame.y1);
        printw(" ");
        SetPos(x, frame.y2);
        printw(" ");
    }
    for (int y = frame.y1 + 1; y < frame.y2; y++) {
        SetPos(frame.x1, y);
        printw(" ");
        SetPos(frame.x2, y);
        printw(" ");
    }
}

void Game::planeMove(char x) {
    drawPlaneToNull();
    for (int i = 0; i < 10; i++) {
        switch (x) {
            case 'a':
                if (position[i][0] != 1)
                    position[i][0]--;
                break;
            case 'd':
                if (position[i][0] != 47)
                    position[i][0]++;
                break;
            case 'w':
                if (position[i][1] != 1)
                    position[i][1]--;
                break;
            case 's':
                if (position[i][1] != 23)
                    position[i][1]++;
                break;
        }
    }
    drawPlane();
}

void Game::bulletMove() {
    for (int i = 0; i < 10; i++) {
        if (bullet[i][1] != 30) {
            SetPos(bullet[i][0], bullet[i][1]);
            printw(" ");
            if (bullet[i][1] != 1)
                bullet[i][1]--;
            else
                bullet[i][1] = 30;
        }
    }
}

void Game::enemyMove() {
    for (int i = 0; i < 8; i++) {
        if (enemy[i].x1 != 0) {
            drawThisEnemyToNull(enemy[i]);
            enemy[i].y1++;
            enemy[i].y2++;
        }
    }
}

void Game::Playing() {
    char x;
    nodelay(stdscr, TRUE);
    while (true) {
        x = getch();
        if (x == 'e') break;
        if (x == 'p') Pause();
        if (x == 'a' || x == 'd' || x == 'w' || x == 's') planeMove(x);
        bulletMove();
        enemyMove();
        drawPlane();
        drawBullet();
        drawEnemy();
        refresh();
        usleep(100000);
    }
}

void Game::Pause() {
    nodelay(stdscr, FALSE);
    char x;
    while (true) {
        x = getch();
        if (x == 'p') {
            nodelay(stdscr, TRUE);
            break;
        }
    }
}

void Game::GameOver() {
    nodelay(stdscr, FALSE);
    clear();
    SetPos(30, 12);
    printw("Game Over!");
    refresh();
    sleep(2);
}

void Game::printScore() {
    SetPos(52, 7);
    printw("%d", score);
}

int main() {
    initscr();
    cbreak();
    noecho();
    HideCursor();
    srand(time(0));

    drawPlaying();
    refresh();
    Game game;
    game.Playing();

    endwin();
    return 0;
}
