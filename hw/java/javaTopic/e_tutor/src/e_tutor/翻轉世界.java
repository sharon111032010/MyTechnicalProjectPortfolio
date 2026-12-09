package e_tutor;

import java.util.Arrays;
import java.util.Scanner;
public class 翻轉世界 {

	public static void main(String[] args) {
//		// TODO Auto-generated method stub
		Scanner scanner=new Scanner(System.in);
		System.out.println("input number :");
		int count=Integer.parseInt(scanner.next()) ;//2
		for (int i = 0; i < count; i++) {
			int countSizeUp=scanner.nextInt();
			int countSizeRL =scanner.nextInt();
//			scanner.nextLine();
			String countNumber[]=new String[countSizeUp];

			for (int j = 0; j <countNumber.length; j++) {
				countNumber[j] = scanner.nextLine();
				System.out.println(countNumber[j]);
//				System.out.println(countNumber[j]);
			}
//			System.out.println(Arrays.toString(countNumber));
			System.out.println();
			
			if (read(countNumber)) {
				System.out.println("go forward");
			}else {

				System.out.println("keep defending");
			}
//			System.out.println(i);
		}
//		String c[][]= {{"1","1","0"},{"0","1","0"},{"0","1","1"}};
//		String arr[]= {"110","010","011"};
//		read(c);
//		System.out.println(read(arr));
//		read(c);
	}

	private static boolean read(String[][] c) {
		// TODO Auto-generated method stub
		String str[][]=new String[c.length][c[0].length];
		for (int i = c.length-1; i >=0; i--) {
			for (int j = c[0].length-1; j >=0; j--) {
//				System.out.println("i , j"+i+" "+j);
				str[c.length-1-i][c[0].length-1-j]=c[i][j];
//				System.out.print(c.length-i-1);
//				System.out.print(c[i][j]);
			}
//			System.out.println();
		}
		for (int i = 0; i < str.length; i++) {
			for (int j = 0; j < str.length; j++) {
				System.out.print(str[i][j]);
			}
			System.out.println();
		}
		return Arrays.deepEquals(c, str);
	}

	private static boolean read(String[] arr) {
		// TODO Auto-generated method stub
		String[] str=new String[arr.length];
		for (int i = arr.length-1; i >=0; i--) {
			str[arr.length-1-i]="";
			for (int j = arr[i].length()-1; j >=0; j--) {
//				System.out.println("i , j"+i+" "+j);
				str[arr.length-1-i]+=arr[i].charAt(j);
//				System.out.println(str[arr.length-1-i]);
//				System.out.print(arr[i].charAt(j));
			}
//			System.out.println();
		}
//
//		for (int i = 0; i < str.length; i++) {
//			for (int j = 0; j < str.length; j++) {
//				System.out.print(arr[i].charAt(j));
//			}
//			System.out.println();
//		}
		return Arrays.equals(arr, str);
	}

	private static boolean read(String string) {
		// TODO Auto-generated method stub
		String str="";
		for (int i = string.length()-1; i >=0; i--) {
			str+= string.charAt(i);
			System.out.println(i);
		}
		return str.equals(string)?true:false;
	}

}
