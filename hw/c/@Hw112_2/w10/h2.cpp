#include <iostream>
using namespace std;

struct RectangularPrism {
    double length;
    double width;
    double height;
};

double calculateVolume(RectangularPrism prism) {
    return prism.length * prism.width * prism.height;
}

int main() {
    RectangularPrism prism;
    
    cout << "請輸入長方體的長度：";
    cin >> prism.length;
    
    cout << "請輸入長方體的寬度：";
    cin >> prism.width;
    
    cout << "請輸入長方體的高度：";
    cin >> prism.height;
    
    double volume = calculateVolume(prism);
    cout << "長方體的體積為：" << volume << endl;

    return 0;
}


