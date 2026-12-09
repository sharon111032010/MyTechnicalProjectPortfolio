package javaProgram;

public class ex6_3 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int ar[][] = {{10, 20, 30, 40},
				{9, 11, 13, 15},
				{-2, -4, -6, -8}};
		array_min(ar);
	}

	private static void array_min(int arr[ ][ ]) {
		// TODO Auto-generated method stub
		int min=arr[0][0];
		for(int i=0 ;i<arr.length;i++) {
			for (int j = 0; j <= arr.length; j++) {
				System.out.printf("%2d ",arr[i][j]);
				if (arr[i][j]<min) {
					min=arr[i][j];
				}
			}
			System.out.println();
		}
		System.out.println("min value: "+min);
	}

}
