package javaProgram;

import java.util.Scanner;

public class onClassW4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int h,num;
		
		Scanner scr =new Scanner(System.in);
		System.out.println("請輸入停車時數:");
		h=scr.nextInt(); 
		if (h>12) num=(12*40)+((h-12)*30);	
		else {
			num=h*40;
		}
		System.out.println("停車"+h+"小時"+",應繳"+num+"元");
		
	}

}
