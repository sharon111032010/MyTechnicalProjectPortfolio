package e_tutor;

import java.util.Arrays;
public class 螺旋矩陣_spiral_matrix {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		marix(3,1);
	}
	/*印出迴旋的數字字串
	 *ex : 1 2 3
	 *     8 9 4
	 *     7 6 5
	 */
	public static void marix(int size, int turn ) {
		// TODO Auto-generated method stub
		//all number is size*size
		int a = 0,upDown=0,RL=0,count=0,time=0;
		int arr[][]=new int [size][size];
		int number[]= new int [size*2-1];
		int temp[]=new int [size*2-1];
//		System.out.println(number.length);
		number[0]= size; 
		int n = size;
		for (int i = 1; i < number.length; i+=2) {
			n--;
			number[i]=n;
			number[i+1]=n; 
//			System.out.println(i);
		}
		temp[0]=number[0];
		for (int i = 0; i < temp.length-1; i++) {
			temp[i+1]= temp[i]+number[i+1];
		}
//		System.out.println(Arrays.toString(temp));
		for (int i = 0; i < size; i++) {
			for (int j = 0; j < size; j++) {
				
				System.out.println("i ,j:"+ upDown+" "+RL );
				a++;
				for (int j2 = 0; j2 < temp.length; j2++) {
//						System.out.println("temp : "+temp[j2]+" a : "+a);
					if (a==temp[j2]+1) {
						count++;
						break;
					}
					if (count==5) {
						count=0;
					}
				}
				arr[upDown][RL]=a;
//				System.out.println("arr : "+arr[upDown][RL]);
//				System.out.println("count :"+count);
				
				switch (count) {
				case 0:
					RL++;
					break;
				case 1:
					upDown++;
					break;
				case 2:
					RL--;
					break;
				case 3:
					upDown--;
					break;
				}
				count++;
//				System.out.print(a);
			}
		}
		for (int i = 0; i < arr.length; i++) {
			for (int j = 0; j < arr.length; j++) {
				System.out.print(arr[i][j]+" ");
			}
			System.out.println();
		}
	}
}
