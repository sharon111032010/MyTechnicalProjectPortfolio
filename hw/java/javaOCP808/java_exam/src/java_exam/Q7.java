package java_exam;

public class Q7 {
	public static void main(String arr[]) {
		int [] x=new int [3];//trying the end => 0 0 0 
		for (int i : x) {
			System.out.println(i);
		}
		int [] xx=null;//=>error
		for (int i : xx) {
			System.out.println(i);
		}
		
	}

}
