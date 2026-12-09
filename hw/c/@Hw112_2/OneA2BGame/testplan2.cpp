#include<iostream>
#include<windows.h>
#include<conio.h>
#include<time.h>
#include<string>
using namespace std;

// Frame structure, for example: enemy aircraft, layout, etc.
typedef struct Frame
{
    COORD position[2];
    int flag;
}Frame;

// Set coordinate point COORD: x, y
void SetPos(COORD a)
{
    HANDLE out = GetStdHandle(STD_OUTPUT_HANDLE);
    SetConsoleCursorPosition(out, a);
}

// Set coordinates by x, y
void SetPos(int i, int j)
{
    COORD pos = { i, j };
    SetPos(pos);
}
// Hide cursor
void HideCursor()
{
    CONSOLE_CURSOR_INFO cursor_info = { 1, 0 };
    SetConsoleCursorInfo(GetStdHandle(STD_OUTPUT_HANDLE), &cursor_info);
}

/* Drawing Settings */
// Row fill
void drawRow(int m, int n1, int n2, char ch)
{
    SetPos(n1, m);
    for (int i = 0; i <= (n2 - n1); i++)
        cout << ch;
}
// Fill coordinates [a, b] with ch under the condition that the ordinate (x) of the two coordinates is equal
void drawRow(COORD a, COORD b, char ch)
{
    if (a.Y == b.Y)
        drawRow(a.Y, a.X, b.X, ch);
    else
    {
        SetPos(0, 25);
        cout << "error code 01: Unable to fill row because the ordinate (x) of the two coordinates is not equal";
        system("pause");
    }
}

// Fill the x column, coordinates [y1, y2] as ch
void drawCol(int x, int y1, int y2, char ch)
{
    int y = y1;
    while (y != y2 + 1)
    {
        SetPos(x, y);
        cout << ch;
        y++;
    }
}
// Fill coordinates [a, b] with ch under the condition that the abscissa (y) of the two coordinates is equal
void drawCol(COORD a, COORD b, char ch)
{
    if (a.X == b.X)
        drawCol(a.X, a.Y, b.Y, ch);
    else
    {
        SetPos(0, 25);
        cout << "error code 02: Unable to fill column because the abscissa (y) of the two coordinates is not equal";
        system("pause");
    }
}

/* Drawing objects: aircraft, enemy aircraft, bullets */
// Top-left coordinates, bottom-right coordinates, fill rows with row, fill columns with col
// Overload
void drawFrame(COORD a, COORD  b, char row, char col)
{
    drawRow(a.Y, a.X + 1, b.X - 1, row);
    drawRow(b.Y, a.X + 1, b.X - 1, row);
    drawCol(a.X, a.Y + 1, b.Y - 1, col);
    drawCol(b.X, a.Y + 1, b.Y - 1, col);
}
void drawFrame(int x1, int y1, int x2, int y2, char row, char col)
{
    COORD a = { x1, y1 };
    COORD b = { x2, y2 };
    drawFrame(a, b, row, col);
}
void drawFrame(Frame frame, char row, char col)
{
    COORD a = frame.position[0];
    COORD b = frame.position[1];
    drawFrame(a, b, row, col);
}

// Game interface drawing
void drawPlaying()
{
    drawFrame(0, 0, 48, 24, '=', '|');//   draw map frame;
    drawFrame(49, 0, 79, 4, '-', '|');//       draw output frame
    drawFrame(49, 4, 79, 9, '-', '|');//       draw score frame
    drawFrame(49, 9, 79, 20, '-', '|');//  draw operate frame
    drawFrame(49, 20, 79, 24, '-', '|');// draw other message frame
    SetPos(52, 6);
    cout << "Score:";
    SetPos(52, 7);
    cout << "Title:";
    SetPos(52, 10);
    cout << "Controls:";
    SetPos(52, 12);
    cout << "  a,s,d,w - Control aircraft movement.";
    SetPos(52, 14);
    cout << "  p - Pause game.";
    SetPos(52, 16);
    cout << "  e - Exit game.";
}

// Generate a random integer between [a, b)
int random(int a, int b)
{
    int c = (rand() % (b - a)) + a;
    return c;
}
// Generate a coordinate within the rectangle covered by two coordinates
COORD random(COORD a, COORD b)
{
    int x = random(a.X, b.X);
    int y = random(a.Y, b.Y);
    COORD c = { x, y };
    return c;
}

// Determine if two frame objects collide
bool  judgeCoordInFrame(Frame frame, COORD spot)
{
    if (spot.X >= frame.position[0].X)
        if (spot.X <= frame.position[1].X)
            if (spot.Y >= frame.position[0].Y)
                if (spot.Y <= frame.position[0].Y)
                    return true;
    return false;
}

// Print coordinates
void printCoord(COORD a)
{
    cout << "( " << a.X << " , " << a.Y << " )";
} 
void printFrameCoord(Frame a)
{
    printCoord(a.position[0]);
    cout << " - ";
    printCoord(a.position[1]);
}

// Game login interface drawing
int drawMenu()
{
    SetPos(30, 1);
    cout << "Aircraft Battle - Liu Jingjing";
    drawRow(3, 0, 79, '-');
    drawRow(5, 0, 79, '-');
    SetPos(28, 4);
    cout << "w and s to select, k to confirm";
    SetPos(15, 11);
    cout << "1. Easy Mode";
    SetPos(15, 13);
    cout << "2. Hard Mode";
    drawRow(20, 0, 79, '-');
    drawRow(22, 0, 79, '-');
    SetPos(47, 11);
    cout << "Enemy Attributes:";
    SetPos(51, 13);
    cout << "Move slowly.";
    SetPos(24, 21);
    int j = 11;
    SetPos(12, j);
    cout << ">>";

    while (1)
    {
        if (_kbhit())
        {
            char x = _getch();
            switch (x)
            {
            case 'w':
            {
                if (j == 13)
                {
                    SetPos(12, j);
                    cout << " ";
                    j = 11;
                    SetPos(12, j);
                    cout << ">>";
                    SetPos(51, 13);
                    cout << "                      ";
                    SetPos(47, 11);
                    cout << "Enemy Attributes:";
                    SetPos(51, 13);
                    cout << "Move slowly.";
                }
                break;
            }
            case 's':
            {
                if (j == 11)
                {
                    SetPos(12, j);
                    cout << " ";
                    j = 13;
                    SetPos(12, j);
                    cout << ">>";
                    SetPos(51, 13);
                    cout << "                      ";
                    SetPos(47, 11);
                    cout << "Enemy Attributes:";
                    SetPos(51, 13);
                    cout << "Move quickly.";
                }
                break;
            }
            case 'k':
            {
                if (j == 8)  return 1;
                else return 2;
            }
            }
        }
    }
}

/* Game class */
class Game
{
public:
    COORD position[10]; // Aircraft coordinate array
    COORD bullet[10]; // Bullet
    Frame enemy[8];  // Random number of enemy aircraft
    int score;  // Score
    int rank;   // Rank
    int rankf;
    string title;
    int flag_rank;

    Game();

    // Initialize all
    void initPlane();
    void initBullet();
    void initEnemy();

    // Initialize one of them
    //void initThisBullet( COORD );
    //void initThisEnemy( Frame );

    void planeMove(char);
    void bulletMove();
    void enemyMove();

    // Fill all
    void drawPlane();
    void drawPlaneToNull();
    void drawBullet();
    void drawBulletToNull();
    void drawEnemy();
    void drawEnemyToNull();

    // Fill one of them
    void drawThisBulletToNull(COORD);
    void drawThisEnemyToNull(Frame);

    void Pause();
    void Playing();
    void judgePlane();
    void judgeEnemy();

    void Shoot();

    void GameOver();
    void printScore();
};

Game::Game()
{
    initPlane();
    initBullet();
    initEnemy();
    score = 0;
    rank = 25;
    rankf = 0;
    flag_rank = 0;
}

// Aircraft initialization
void Game::initPlane()
{
    COORD centren = { 39, 22 };
    position[0].X = position[6].X = centren.X;
    position[1].X = centren.X - 2;
    position[2].X = position[5].X = position[8].X = centren.X - 1;
    position[3].X = position[7].X = position[9].X = centren.X + 1;
    position[4].X = centren.X + 2;
    for (int i = 0; i <= 4; i++)
        position[i].Y = centren.Y;
    for (int i = 5; i <= 7; i++)
        position[i].Y = centren.Y - 1;
    position[8].Y = centren.Y + 1;
    position[9].Y = centren.Y + 1;

}
// Draw aircraft
void Game::drawPlane()
{
    for (int i = 0; i < 10; i++)
    {
        SetPos(position[i]);
        if (i == 0 || i== 8 || i==9)
            cout << "*";
        else if (i == 5)
            cout << "/";
        else if (i == 6)
            cout << "=";
        else if (i == 7)
            cout << "\\";
        else if (i == 1 || i== 2)
            cout << "<";
        else if (i == 3 || i== 4)
            cout << ">";
    }
}
// Clear aircraft
void Game::drawPlaneToNull()
{
    for (int i = 0; i < 10; i++)
    {
        SetPos(position[i]);
        cout << " ";
    }
}

// Bullet initialization
void Game::initBullet()
{
    for (int i = 0; i < 10; i++)
        bullet[i].Y = 30;
}
// Draw bullet
void Game::drawBullet()
{
    for (int i = 0; i < 10; i++)
    {
        if (bullet[i].Y != 30)
        {
            SetPos(bullet[i]);
            cout << "^";
        }
    }
}
// Clear bullet
void Game::drawBulletToNull()
{
    for (int i = 0; i < 10; i++)
        if (bullet[i].Y != 30)
        {
            COORD pos = { bullet[i].X, bullet[i].Y + 1 };
            SetPos(pos);
            cout << " ";
        }
}

// Initialize enemy aircraft
void Game::initEnemy()
{
    COORD a = { 1, 1 };
    COORD b = { 45, 15 };
    for (int i = 0; i < 8; i++)
    {
        enemy[i].position[0] = random(a, b);
		enemy[i].position[1].X = enemy[i].position[0].X + 2;
        enemy[i].position[1].Y = enemy[i].position[0].Y + 1;
    }

}
// Draw enemy aircraft
void Game::drawEnemy()
{
    for (int i = 0; i < 8; i++){
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X, enemy[i].position[0].X, '\\');
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X+1, enemy[i].position[0].X+1, '+');
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X+2, enemy[i].position[0].X+2, '/');
		drawRow(enemy[i].position[0].Y+1, enemy[i].position[0].X+1, enemy[i].position[0].X+1, '|');
		}
}
// Clear enemy aircraft
void Game::drawEnemyToNull()
{
    for (int i = 0; i < 8; i++)
    {
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X, enemy[i].position[0].X, ' ');
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X+1, enemy[i].position[0].X+1, ' ');
		drawRow(enemy[i].position[0].Y, enemy[i].position[0].X+2, enemy[i].position[0].X+2, ' ');
		drawRow(enemy[i].position[0].Y+1, enemy[i].position[0].X+1, enemy[i].position[0].X+1, ' ');	
    }
}

// Pause the game
void Game::Pause()
{
    SetPos(61, 2);
    cout << "               ";
    SetPos(61, 2);
    cout << "Paused...";
    char c = _getch();
    while (c != 'p')
        c = _getch();
    SetPos(61, 2);
    cout << "         ";
}

// Move aircraft
void Game::planeMove(char x)
{
    if (x == 'a')
        if (position[1].X != 1)
            for (int i = 0; i <= 9; i++)
                position[i].X -= 2;

    if (x == 's')
        if (position[7].Y != 23)
            for (int i = 0; i <= 9; i++)
                position[i].Y += 1;

    if (x == 'd')
        if (position[4].X != 47)
            for (int i = 0; i <= 9; i++)
                position[i].X += 2;

    if (x == 'w')
        if (position[5].Y != 3)
            for (int i = 0; i <= 9; i++)
                position[i].Y -= 1;
}

// Move bullet
void Game::bulletMove()
{
    for (int i = 0; i < 10; i++)
    {
        if (bullet[i].Y != 30)
        {
            bullet[i].Y -= 1;
            if (bullet[i].Y == 1)
            {
                COORD pos = { bullet[i].X, bullet[i].Y + 1 };
                drawThisBulletToNull(pos);
                bullet[i].Y = 30;
            }

        }
    }
}

// Move enemy aircraft
void Game::enemyMove()
{
    for (int i = 0; i < 8; i++)
    {
        for (int j = 0; j < 2; j++)
            enemy[i].position[j].Y++;

        if (24 == enemy[i].position[1].Y)
        {
        	// Aircraft flies out of the screen, deduct points 
        	score -= 1; 
            COORD a = { 1, 1 };
            COORD b = { 45, 3 };
            enemy[i].position[0] = random(a, b);
            enemy[i].position[1].X = enemy[i].position[0].X + 2;
            enemy[i].position[1].Y = enemy[i].position[0].Y + 1;
        }
    }
}

// Aircraft judgment: crash judgment 
void Game::judgePlane()
{
    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 9; j++)
            if (judgeCoordInFrame(enemy[i], position[j]))
            {
                SetPos(62, 1);
                cout << "Crashed";
                drawFrame(enemy[i], '+', '+');
                Sleep(1000);
                GameOver();
                break;
            }
}

void Game::drawThisBulletToNull(COORD c)
{
    SetPos(c);
    cout << " ";
}

void Game::drawThisEnemyToNull(Frame f)
{
//    drawFrame(f, ' ', ' ');
	drawRow(f.position[0].Y, f.position[0].X, f.position[0].X, ' ');
	drawRow(f.position[0].Y, f.position[0].X+1, f.position[0].X+1, ' ');
	drawRow(f.position[0].Y, f.position[0].X+2, f.position[0].X+2, ' ');
	drawRow(f.position[0].Y+1, f.position[0].X+1, f.position[0].X+1, ' ');	
}

// Enemy judgment: hit scoring 
void Game::judgeEnemy()
{
    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 10; j++)
            if (judgeCoordInFrame(enemy[i], bullet[j]))
            {
            	// Hit, add points 
                score += 1;
                drawThisEnemyToNull(enemy[i]);
                COORD a = { 1, 1 };
                COORD b = { 45, 3 };
                enemy[i].position[0] = random(a, b);
                enemy[i].position[1].X = enemy[i].position[0].X + 2;
                enemy[i].position[1].Y = enemy[i].position[0].Y + 1;
                drawThisBulletToNull(bullet[j]);
                bullet[j].Y = 30;
            }
}

// Shooting 
void Game::Shoot()
{
    for (int i = 0; i < 10; i++)
        if (bullet[i].Y == 30)
        {
            bullet[i].X = position[5].X;
            bullet[i].Y = position[5].Y - 1;
            break;
        }
}

// Print score, score level division 
void Game::printScore()
{
    if (score < 0) score = 0;
    SetPos(59, 6);
    cout << score;
    if (score > 50 && flag_rank == 0) { rank -= 5; flag_rank = 1; }
    if (score > 200 && flag_rank == 1) { rank -= 5; flag_rank = 2; }
    if (score > 500 && flag_rank == 2) { rank -= 5; flag_rank = 3; }
    if (score > 1000 && flag_rank == 3) { rank -= 5; flag_rank = 4; }
    if (score > 2000 && flag_rank == 4) { rank -= 5; flag_rank = 5; }
}

// Game over processing 
void Game::GameOver()
{
    system("cls");
    SetPos(35, 10);
    cout << "Game Over!";
    SetPos(35, 12);
    cout << "Your Score: " << score;
    SetPos(33, 14);
    cout << "Press any key to exit...";
    char c = _getch();
    exit(0);
}

// Play interface 
void Game::Playing()
{
    int i = 0;
    while (1)
    {
        if (_kbhit())
        {
            char x = _getch();
            if (x == 'e') { GameOver(); break; }
            else if (x == 'p') Pause();
            else planeMove(x);
            if (x == 'k') Shoot();
        }
        if (i % 4 == 0) enemyMove();
        bulletMove();
        drawEnemy();
        drawPlane();
        drawBullet();
        judgePlane();
        judgeEnemy();
        printScore();
        Sleep(rank);
        drawPlaneToNull();
        drawBulletToNull();
        drawEnemyToNull();
        i++;
    }
}

int main()
{
    HideCursor();
    srand((unsigned int)time(NULL));
    Game a;
    drawMenu();
    a.Playing();
    return 0;
}

