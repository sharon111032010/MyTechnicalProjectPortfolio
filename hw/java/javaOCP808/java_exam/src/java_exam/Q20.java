package java_exam;

public class Q20 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int arr[] = {1,2,3};
		for (int var : arr) {
			int i = 1;
			while (i<=var);//無窮迴圈
			System.out.println(i++);
		}
	}
}
