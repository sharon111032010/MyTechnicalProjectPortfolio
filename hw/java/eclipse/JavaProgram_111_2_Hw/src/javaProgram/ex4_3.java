package javaProgram;
public class ex4_3 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int i = 1;
		do {
			for (int j =1 ;j<=9; j++)
				System.out.printf("%d x %d = %2d ",i , j,j*i);
			i++;
			System.out.println();
		} while (i<=9);
	}
}
