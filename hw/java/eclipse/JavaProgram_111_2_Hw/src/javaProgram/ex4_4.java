package javaProgram;

import java.util.Scanner;

public class ex4_4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Scanner scanner=new Scanner(System.in);
		int password = 1234 , count=0;
		System.out.print("請輸入密碼：");
		int inputPassword=scanner.nextInt();
		while(password!=inputPassword){
			System.out.println("密碼錯誤，請再試一次\n");
			if (count>=4) {
				System.out.print("密碼輸入五次皆不正確，驗證失敗！");
				break;
			}
			count++;
			System.out.print("請輸入密碼：");
			inputPassword=scanner.nextInt();
		}
		if (password==inputPassword)
			System.out.println("驗證成功");
	}

}
