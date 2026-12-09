package javastart;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Loto {
	private int num;
	
	public void produce() {
		int lis[]=new int[49];
		for (int i=1 ;i<=49;i++) 
			lis[i-1]=i;
		System.out.print("樂透碼：");
		for (int i=0;i<6;i++) {
			System.out.print(" "+lis[(int)(Math.random()*48+1)]);
		}
		System.out.println();

	}
	
	public void choose() throws IOException {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		System.out.print("請輸入樂透：");
		int i=0 ,number;
		int lis[]=new int[6];
		 do{
			System.out.print("第"+(i+1)+"個：");
			number = Integer.parseInt(br.readLine());
			
			if (number>49 || number<=0)
				i--;
			for (int j=0;j<lis.length;j++) {
				if ( i>0 && number==lis[j] )
					i--;
				else if (i==0){
				}
				else {}
			lis[i]=number;

			i++;
		}
		 }while(i<=5);
		 new print().arrayOne(lis,"s");
		
	}
}
