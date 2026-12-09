package javanew;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Arrays;

public class Loto {

	BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
	private int count = 0;
	private int arr[][];//all loto arr
	private int num[];
	private int cpnum[];
	
	public Loto() {
		// TODO Auto-generated constructor stub
		System.out.println("Loto 建構元");
	}
	public void playLotoGame() throws NumberFormatException, IOException {
		num=new int[6];//p
		num= uesrInputNumber();
		cpnum= printLoto(new int[1][6])[0];
		than(num, cpnum);
		
	}
	public int[][] playOn() throws NumberFormatException, IOException {
		System.out.print("輸入組數：");
		count=Integer.parseInt(bufferedReader.readLine());
		arr=new int[count][6];
		arr= printLoto(arr);
		return arr;
	}
	protected void than(int num[] ,int cpnum[]) {
		int a=0;
		for (int i = 0; i < num.length; i++) {
			for (int j : num) {
				if (num[i]==j) {
					a++;
					System.out.println(num[i]);
				} 
				System.out.println();
			}
		}
	}
	protected int[] uesrInputNumber() throws NumberFormatException, IOException {
		//count=Integer.parseInt(bufferedReader.readLine());
		num = new int[6];
		for (int i = 49; i < num.length+49; i++) {
			num[i-49]=i+1;
		}
		return inputThan(num);
	}
	protected int[] inputThan(int num[]) throws NumberFormatException, IOException {
		int a=0;
		for (int i = 0; i < num.length; i++) {
			System.out.print("please insput loto number "+(i+1)+" ？：");
			num[i] = Integer.parseInt(bufferedReader.readLine());
			for (int j : num) {
				if (num[i]==j)
					a++;
			}if (a>=2) {
				i--;
				a=0;
				System.out.println("input error , have same number");
			}else {
				a=0;
			}if (num[i]<1 || num[i]>49) {
				i--;	
				System.out.println("input error");
				a=0;
			}
		}
		return num;
	}
	// random
	protected int [] random(int tmpe[]) {
		//number 1~49
		for (int i = 0; i < tmpe.length; i++) {
			tmpe[i]=i+1;
		}
		//number_tmpe random
		for (int i = 0; i <arr.length; i++) {
			for (int j = 0; j < 1000; j++) {
				int a ,num ;
				num=(int)(Math.random()*49)+1;
				a=tmpe[num-1];
				tmpe[num-1]=tmpe[0];
				tmpe[0]=a;
			}
		}
		return tmpe ;
	}
	//print loto
	protected int[][] printLoto(int arr[][]) {
		for (int i = 0; i <arr.length; i++) {
			int tmpe[]= random(new int [49]);
			System.out.print("第"+(i+1)+"組 ");
			for (int j = 0; j < arr[i].length; j++) {
				arr[i][j]=tmpe[j];
			}
			Arrays.sort(arr[i]);
			for (int j = 0; j < arr[i].length; j++) {
				System.out.print(arr[i][j]+" ");
			}
			System.out.println();
		}
	return arr;
	}

}
