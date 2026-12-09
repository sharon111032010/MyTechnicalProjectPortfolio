#include <ncurses.h>
#include <vector>
#include <cstdlib>
#include <ctime>

class Bullet {
public:
    int x, y;
    Bullet(int x, int y) : x(x), y(y) {}
};

class Game {
private:
    int planeX, planeY;
    std::vector<Bullet> bullets;

public:
    Game() {
        planeX = COLS / 2;
        planeY = LINES - 2;
    }

    void movePlane(int dx) {
        int newX = planeX + dx;
        if (newX >= 0 && newX < COLS) {
            planeX = newX;
        }
    }

    void shoot() {
        bullets.push_back(Bullet(planeX, planeY - 1));
    }

    void update() {
        for (auto& bullet : bullets) {
            bullet.y -= 1;
        }

        bullets.erase(std::remove_if(bullets.begin(), bullets.end(),
                    [](Bullet& b) { return b.y < 0; }),
                bullets.end());
    }

    void draw() {
        clear();
        mvprintw(planeY, planeX, "A");
        for (auto& bullet : bullets) {
            mvprintw(bullet.y, bullet.x, "|");
        }
        refresh();
    }
};

int main() {
    initscr();
    cbreak();
    noecho();
    curs_set(0);
    keypad(stdscr, TRUE);
    nodelay(stdscr, TRUE);

    Game game;

    while (true) {
        int ch = getch();
        if (ch == 'q') {
            break;
        } else if (ch == KEY_LEFT) {
            game.movePlane(-1);
        } else if (ch == KEY_RIGHT) {
            game.movePlane(1);
        } else if (ch == ' ') {
            game.shoot();
        }

        game.update();
        game.draw();
        napms(50); // 控制游戏速度
    }

    endwin();
    return 0;
}

