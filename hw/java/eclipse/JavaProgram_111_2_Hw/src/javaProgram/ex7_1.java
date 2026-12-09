package javaProgram;
public class ex7_1 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Ctest ctest = new Ctest();
		ctest.a=10;
		ctest.b=15;
		System.out.println(ctest.a+"\n"+ctest.b);
		ctest.c=factorial(ctest.a)+factorial(ctest.b);
		System.out.println(ctest.c);
	}
	private static int factorial(int number) {
		// TODO Auto-generated method stub
		if(number==0)
			return 1;
		else {
			return number*factorial(number-1);
		}
	}
}
class Ctest
{
    int a;
    int b;
    int c;
}
