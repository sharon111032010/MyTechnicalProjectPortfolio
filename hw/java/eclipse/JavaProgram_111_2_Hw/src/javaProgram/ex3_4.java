package javaProgram;

import java.util.Scanner;

public class ex3_4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scr = new Scanner(System.in);
		System.out.print("天數：");
		int c = scr.nextInt();
		int f = c/7;
		int d = c%7;
		System.out.println("週："+f);
		System.out.println("天："+d);

	}

}
