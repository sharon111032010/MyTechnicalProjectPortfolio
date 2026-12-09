package javaProgram;

import java.util.Scanner;

public class ex6_2 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scrScanner = new Scanner(System.in);
		System.out.print("請輸入名字(英文)：");
		String nameString =scrScanner.next();
		System.out.print("請輸入生日(年月日8月數)：");
		int br= scrScanner.nextInt();
		basic_info(nameString, br);
	}

	private static void basic_info(String name, int bt) {
		// TODO Auto-generated method stub
		System.out.println("name: "+name+"  birthday: "+bt);
	}

}
