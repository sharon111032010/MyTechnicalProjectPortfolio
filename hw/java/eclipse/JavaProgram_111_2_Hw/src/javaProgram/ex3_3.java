package javaProgram;

import java.util.Scanner;

public class ex3_3 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scr = new Scanner(System.in);
		System.out.print("請輸入攝氏溫度：");
		int c = scr.nextInt();
		int f = (c*9/5)+32;
		System.out.println("華氏溫度："+f);
	}

}
