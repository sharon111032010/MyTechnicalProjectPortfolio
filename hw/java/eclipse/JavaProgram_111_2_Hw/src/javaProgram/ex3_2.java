package javaProgram;

public class ex3_2 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		 int a=10 ,b=20;
		 System.out.println("a="+a+",b="+b);
		 a*=b;
		 System.out.println("a*=b : a="+a+", b="+b );
		 
		 a=10;b=20;
		 System.out.println("a="+a+",b="+b);
		 b += a;
		 System.out.println("b += a : a="+a+", b="+b );
		 
		 a=10;b=20;
		 System.out.println("a="+a+",b="+b);
		 a /= 5;
		 System.out.println("a /= 5 : a="+a+", b="+b );
		 
		 a=10;b=20;
		 System.out.println("a="+a+",b="+b);
		 b %= 10;
		 System.out.println("b %= 10 : a="+a+", b="+b );
		 
		 a=10;b=20;
		 System.out.println("a="+a+",b="+b);
		 a%=--b;
		 System.out.println("a % = - - b : a="+a+", b="+b );
			 
	}

}
