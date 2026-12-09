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
            cout <<win[index].id << endl;
        }
        static double average(CWin *w,int size)
        {
            int sum=0;
            for(int i=0; i<size; i++)
            {
                sum+=w[i].area();
            }
            
            return (double)sum/size;
        
        }
        static CWin compare(CWin *obj1, CWin *obj2)
        {
            if(obj1->area()>obj2->area())
            {
                return *obj1;
            }
            else
            {
                return *obj2;
            }
        }
};
int main()
{
    CWin win[3];
    win[0].set_member('A', 60, 1);
    win[1].set_member('B', 40,1);
    win[2].set_member('C',30,1);
    cout<<CWin::compare(&win[0],&win[2]).area();
}
