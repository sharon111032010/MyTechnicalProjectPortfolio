package javanew;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Arrays;

public class 價格 {
	public static void main(String a[]) throws NumberFormatException, IOException {
		BufferedReader bufferedReader=new BufferedReader(new InputStreamReader(System.in));
		System.out.print("商品樣數為？：");
		int priceCount=Integer.parseInt(bufferedReader.readLine());
		int priceUserInput[]=new int [priceCount];
		for (int i = 0; i < priceUserInput.length; i++) {
			System.out.println("請輸入各項價格?:");
			priceUserInput[i]=Integer.parseInt(bufferedReader.readLine());
		}
		int price[]= {10,20,40,30,20};
		int count[][]= {{100,200,100,200,110},
						{200,100,100,200,100},
						{100,200,200,100,200}};
		int num[]=new int [3];
		for (int i = 0; i < count.length; i++) {
			for (int j = 0; j < price.length; j++) {
				num[i]+=count[i][j]*price[j];
			}
			System.out.println("第"+(i+1)+"個 金額為："+num[i]);
		}
		
//		System.out.println(Arrays.toString(num));
	}

}
