package e_tutor;

import java.lang.reflect.Array;
import java.util.Arrays;

public class Sort {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String arr[]= { "38", "16", "98", "26", "13", "46", "51" } ;
		sort(5,arr);
//		change(arr);
	}
	/*把個位數由小到大排。接著，如果個位數字一樣的話，他會將這些數字，由大至小排。
	例如，如果數字有 38 106 98 26 13 46 51 的話，那麼 51 會排最前面，因為個位數字 1 是其中最小的一個。
	而 106 26 46 這三個數字，個位數同樣都是 6，所以明明會直接將他們由大至小排，也就是 106 46 26。
	所以，排好之後是：51 13 106 46 26 98 38，請你幫他輸出最終結果吧！
	 * */

	public static String [] change(String[] arr,int j,int jj) {
		// TODO Auto-generated method stub
			String  temp="";
			temp=arr[j];
			arr[j]=arr[jj];
			arr[jj]=temp;
		return arr;
	}

	private static void sort(int number, String[] arr) {
		// TODO Auto-generated method stub
//		String  temp="";
		for (int i = 0; i < arr.length-1; i++) {
			 for ( int j = 0; j < arr.length-1; j++) {
				 char a = arr[j].charAt(arr[j].length()-1);//第j+1個 的最後一個字元 
				 char b = arr[j+1].charAt(arr[j+1].length()-1);//第j+1個 的最後一個字元
				 //個位數比較
				 if (a>b) {
					 change(arr, j, j+1);//做泡沫排序
				 }
				 //個位數相等則坐前面位數的比較
				 else if(a==b)
					 if (arr[j].length()>arr[j+1].length()) {
						 change(arr, j, j+1);
					}else {
						char c=0 ,d=0;
						for (int k = 0; k < arr[j].length(); k++) {
							c = arr[j].charAt(k);
							d = arr[j+1].charAt(k);
							if (c>d) {
								change(arr, j, j+1);
								break;
							}
						}
						
					}
//					 if (Integer.parseInt(arr[j])>Integer.parseInt(arr[j+1])){
//						 tamp=Integer.parseInt(arr[j]);
//						 arr[j]=arr[j+1];
//						 arr[j+1]=tamp+"";
//						 System.out.println(arr[j]);
//					 }
			 }
			 System.out.println( Arrays.toString(arr));
		}
//		System.out.println(min);
//		for (String string : arr) {
//			char a= string.charAt(string.length()-1);
//			int b= Integer.parseInt(a+"");
//			if (b<min) {
//				min=b;
//			}
//			System.out.println(a);
//		}
		
	}

}
