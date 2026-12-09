package javanew;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class gestsPassword {

	public static void main(String[] args) {
		int num;
		BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
		System.out.println("請猜數字1~100:");
		try {
			num=Integer.parseInt( bufferedReader.readLine());
		} catch (Exception e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
			System.out.println("輸入錯誤");
		}

	}

}
