#include <iostream>
#include <cstdlib>
using namespace std;
class CWin
{
    private:
        char id;
        int width;
        int height;
    public:
        void set_member(char i, int w, int h)
        {
            id=i;
            width=w;
            height=h;
        }
        int area(void)
        {
            return width*height;
        }
        static void largest(CWin win[],int n)
        {
            int max=0;
            int index=0;
            for(int i=0; i<3; i++)
            {
                if(win[i].area()>max)
                {
                    index=i;
                    max=win[i].area();
                }
            }
            cout << win[index].id << endl;
        }
};
int main()
{
    CWin win[3];
    win[0].set_member('A', 50, 70);
    win[1].set_member('B', 70,60);
    win[2].set_member('C',90,50);
    CWin::largest(win,3);

}
