package javaProgram;

import java.util.Scanner;

public class ex4_1 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scrScanner = new Scanner(System.in);
		System.out.print("請輸入一個正整數：");
		int num=scrScanner.nextInt();
		if (num%2==0 && num>0)
			System.out.println("偶數");
		else if  (num%2==1 && num>0)
			System.out.println("奇數");
		else 
			System.out.println("輸入錯誤");
	}

}
