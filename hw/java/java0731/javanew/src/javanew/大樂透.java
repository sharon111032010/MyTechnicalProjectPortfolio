package javanew;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.stream.IntStream;

public class 大樂透 {

	public static void main(String[] args) throws NumberFormatException, IOException {
		// TODO Auto-generated method stub
		System.out.print("要簽幾組？：");
		BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
		int count = Integer.parseInt(bufferedReader.readLine());
		//number 1~49
		int tmpe[]=new int [49];
		for (int i = 0; i < tmpe.length; i++) {
			tmpe[i]=i+1;
		}
		int arr[][]=new int[count][6];//all loto arr
		//number_tmpe random
		for (int i = 0; i <arr.length; i++) {
			for (int j = 0; j < 1000; j++) {
				int a ,num ;
				num=(int)(Math.random()*49)+1;
				a=tmpe[num-1];
				tmpe[num-1]=tmpe[0];
				tmpe[0]=a;
				}
			System.out.print("第"+(i+1)+"組 ");
			for (int j = 0; j < arr[i].length; j++) {
				arr[i][j]=tmpe[j];
			}
			//Arrays.sort(arr[i]);
			for (int j = 0; j < arr[i].length; j++) {
				System.out.print(arr[i][j]+" ");
			}
			System.out.println();
			Arrays.sort(arr[i]);
			System.out.print("-->小到大：");
			for (int j = 0; j < arr[i].length; j++) {
				System.out.print(arr[i][j]+" ");
			}
			System.out.print("\n-->大到小：");
			for (int j = arr[i].length-1; j > 0; j--) {
				System.out.print(arr[i][j]+" ");
			}
			System.out.println();

		}

		
	}

}
