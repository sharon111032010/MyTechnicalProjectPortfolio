/**費氐數列
fn=1,n=1,n=2
fn=fn-1+fn-2,n>=3
遞迴fib函數算fib(48)
*/
#include <iostream>
using namespace std;
// 递归计算斐波那契数列的函数
unsigned long long fibonacci(int n);

int main() {
    int n = 48;
    unsigned long long result = fibonacci(n);
    cout << "fib(" << n << ") = " << result << endl;
    return 0;
}
// 递归计算斐波那契数列的函数定义
unsigned long long fibonacci(int n) {
    if (n <= 1) {
        return n;
    } else {
        return fibonacci(n - 1) + fibonacci(n - 2);
    }
}

