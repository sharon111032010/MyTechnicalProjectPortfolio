package javaProgram;

import java.util.Scanner;

public class ex6_4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scrScanner=new Scanner(System.in);
		System.out.print("請輸入一個正整數：");
		factorial(scrScanner.nextInt());
	}

	private static void factorial(int i) {
		// TODO Auto-generated method stub
		int num=i;
		for (int j = i-1; j > 0; j--) {
			num*=j;
		}
		System.out.println(num);
	}

}
