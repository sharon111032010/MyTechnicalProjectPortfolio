package javaProgram;
public class ex5_2 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int B[]={1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12};
		System.out.print("B 陣列的長度為 "+B.length);
		for(int i =0;i<=B.length;i++) {
			switch (i) {
			case 1:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 2:
				System.out.printf("%2d 月共有 %d 天",i,28);
				break;
			case 3:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 4:
				System.out.printf("%2d 月共有 %d 天",i,30);
				break;
			case 5:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 6:
				System.out.printf("%2d 月共有 %d 天",i,30);
				break;
			case 7:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 8:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 9:
				System.out.printf("%2d 月共有 %d 天",i,30);
				break;
			case 10:
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			case 11:
				System.out.printf("%2d 月共有 %d 天",i,30);
				break;
			case 12 :
				System.out.printf("%2d 月共有 %d 天",i,31);
				break;
			default:
				break;
			}
			System.out.println();
		}}}
