#include<iostream>
#include<windows.h>
#include<conio.h>
#include<time.h>
#include<string>
using namespace std;

// Frame structure, e.g., enemy aircraft, layout, etc.
typedef struct Frame
{
    COORD position[2];
    int flag;
}Frame;

// Set coordinates COORD: x, y
void SetPos(COORD a)
{
    HANDLE out = GetStdHandle(STD_OUTPUT_HANDLE);
    SetConsoleCursorPosition(out, a);
}

// Set coordinates x, y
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

/* Drawing settings */
// Row fill
void drawRow(int m, int n1, int n2, char ch)
{
    SetPos(n1, m);
    for (int i = 0; i <= (n2 - n1); i++)
        cout << ch;
}

// Fill coordinates [a, b] with the same y coordinate with character ch
void drawRow(COORD a, COORD b, char ch)
{
    if (a.Y == b.Y)
        drawRow(a.Y, a.X, b.X, ch);
    else
    {
        SetPos(0, 25);
        cout << "error code 01: Unable to fill row because the y coordinates of the two points are not equal";
        system("pause");
    }
}

// Fill the x column, coordinates [y1, y2], with character ch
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

// Fill coordinates [a, b] with the same x coordinate with character ch
void drawCol(COORD a, COORD b, char ch)
{
    if (a.X == b.X)
        drawCol(a.X, a.Y, b.Y, ch);
    else
    {
        SetPos(0, 25);
        cout << "error code 02: Unable to fill column because the x coordinates of the two points are not equal";
        system("pause");
    }
}

/* Drawing corresponding objects: aircraft, enemy aircraft, bullets */
// Top-left corner coordinates, bottom-right corner coordinates, fill row with row, fill column with col
// Overloading
void drawFrame(COORD a, COORD b, char row, char col)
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
    drawFrame(0, 0, 48, 24, '=', '|');// draw map frame;
    drawFrame(49, 0, 79, 4, '-', '|');// draw output frame
    drawFrame(49, 4, 79, 9, '-', '|');// draw score frame
    drawFrame(49, 9, 79, 20, '-', '|');// draw operate frame
    drawFrame(49, 20, 79, 24, '-', '|');// draw other message frame
    SetPos(52, 6);
    cout << "Score:";
    SetPos(52, 7);
    cout << "Title:";
    SetPos(52, 10);
    cout << "Controls:";
    SetPos(52, 12);
    cout << "  a,s,d,w to move the aircraft.";
    SetPos(52, 14);
    cout << "  p to pause the game.";
    SetPos(52, 16);
    cout << "  e to quit the game.";
}

// Generate a random integer in the range [a, b)
int random(int a, int b)
{
    int c = (rand() % (b - a)) + a;
    return c;
}

// Generate a coordinate within the rectangle enclosed by two coordinates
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
    cout << "Aircraft War - Liu Jingjing";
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
    cout << "Moves at a slower speed.";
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
                    cout << "                       ";
                    SetPos(47, 11);
                    cout << "Enemy Attributes:";
                    SetPos(51, 13);
                    cout << "Moves at a slower speed.";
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
                    cout << "                       ";
                    SetPos(47, 11);
                    cout << "Enemy Attributes:";
                    SetPos(51, 13);
                    cout << "Moves faster.";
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

    // Initialize everything
    void initPlane();
    void initBullet();
    void initEnemy();

    // Initialize one of them
    //void initThisBullet( COORD );
    //void initThisEnemy( Frame );

    void planeMove(char);
    void bulletMove();
    void enemyMove();

    // Fill everything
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
        if (i == 0 || i == 8 || i == 9)
            cout << "*";
        else if (i == 5)
            cout << "/";
        else if (i == 6)
            cout << "=";
        else if (i == 7)
            cout << "\\";
        else if (i == 1 || i == 2)
            cout << "<";
        else if (i == 3 || i == 4)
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

// Draw bullets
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

// Clear bullets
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
        Frame c;
        c.position[0] = random(a, b);
        c.position[1] = { c.position[0].X + 2,c.position[0].Y + 1 };
        c.flag = 1;
        enemy[i] = c;
    }
}

// Draw enemy aircraft
void Game::drawEnemy()
{
    for (int i = 0; i < 8; i++)
        if (enemy[i].flag == 1)
            drawFrame(enemy[i], '-', '|');
}

// Clear enemy aircraft
void Game::drawEnemyToNull()
{
    for (int i = 0; i < 8; i++)
        if (enemy[i].flag == 1)
            drawFrame(enemy[i], ' ', ' ');
}

// Clear an enemy aircraft
void Game::drawThisEnemyToNull(Frame a)
{
    drawFrame(a, ' ', ' ');
}

// Move the aircraft
void Game::planeMove(char key)
{
    drawPlaneToNull();
    switch (key)
    {
    case 'w':
        for (int i = 0; i < 10; i++)
            position[i].Y--;
        break;
    case 's':
        for (int i = 0; i < 10; i++)
            position[i].Y++;
        break;
    case 'a':
        for (int i = 0; i < 10; i++)
            position[i].X--;
        break;
    case 'd':
        for (int i = 0; i < 10; i++)
            position[i].X++;
        break;
    }
    drawPlane();
}

// Move the bullet
void Game::bulletMove()
{
    drawBulletToNull();
    for (int i = 0; i < 10; i++)
        bullet[i].Y--;
    drawBullet();
}

// Move enemy aircraft
void Game::enemyMove()
{
    drawEnemyToNull();
    for (int i = 0; i < 8; i++)
        if (enemy[i].flag == 1)
        {
            enemy[i].position[0].Y += 0;
            enemy[i].position[1].Y += 0;
        }
    drawEnemy();
}

// Game pause
void Game::Pause()
{
    SetPos(53, 23);
    cout << "Pause...";
    while (1)
    {
        if (_kbhit())
        {
            char temp = _getch();
            if (temp == 'p')
            {
                SetPos(53, 23);
                cout << "        ";
                break;
            }
        }
    }
}

// Determine if the aircraft collides with the enemy aircraft
void Game::judgePlane()
{
    for (int i = 0; i < 8; i++)
        if (enemy[i].flag == 1)
            for (int j = 0; j < 10; j++)
                if (judgeCoordInFrame(enemy[i], position[j]))
                {
                    GameOver();
                    return;
                }
}

// Determine if the bullet hits the enemy aircraft
void Game::judgeEnemy()
{
    for (int i = 0; i < 8; i++)
    {
        if (enemy[i].flag == 1)
        {
            for (int j = 0; j < 10; j++)
            {
                if (bullet[j].Y <= 0)   bullet[j].Y = 30;
                if (judgeCoordInFrame(enemy[i], bullet[j]))
                {
                    enemy[i].flag = 0;
                    bullet[j].Y = 30;
                    score += 10;
                    rankf++;
                }
            }
        }
    }
    if (rankf >= rank)
    {
        rankf = 0;
        rank += 25;
        flag_rank++;
    }
}

// Generate bullets
void Game::Shoot()
{
    for (int i = 0; i < 10; i++)
    {
        if (bullet[i].Y == 30)
        {
            bullet[i].X = position[0].X + 2;
            bullet[i].Y = position[0].Y;
            return;
        }
    }
}

// Game over
void Game::GameOver()
{
    SetPos(53, 23);
    cout << "Game Over...";
    while (1);
}

// Print the score
void Game::printScore()
{
    SetPos(58, 6);
    cout << score;
}

int main()
{
    // Turn off the cursor
    HideCursor();

    // Drawing the game interface
    drawPlaying();

    // Choose game mode
    int mode = drawMenu();

    // Initialize the game
    Game game;

    // Main loop
    while (1)
    {
        // If it's not paused, move the aircraft and bullets
        if (!game.flag_rank)
        {
            if (mode == 1)
            {
                if (game.score >= 300)    game.rank = 20;
                if (game.score >= 500)    game.rank = 15;
                if (game.score >= 700)    game.rank = 10;
                if (game.score >= 900)    game.rank = 5;
            }
            else
            {
                if (game.score >= 300)    game.rank = 15;
                if (game.score >= 500)    game.rank = 10;
                if (game.score >= 700)    game.rank = 5;
                if (game.score >= 900)    game.rank = 2;
            }

            game.drawPlane();
            game.drawBullet();
            game.drawEnemy();
            game.printScore();
            game.Shoot();
            game.planeMove('w');
            game.planeMove('s');
            game.planeMove('a');
            game.planeMove('d');
            game.bulletMove();
            game.enemyMove();
            game.judgePlane();
            game.judgeEnemy();
        }

        // Pause
        if (_kbhit())
        {
            char temp = _getch();
            if (temp == 'p')
                game.Pause();
            if (temp == 'e')
                game.GameOver();
        }
        if (game.flag_rank == 5)
        {
            game.GameOver();
            break;
        }
        Sleep(game.rank);
    }

    return 0;
}

