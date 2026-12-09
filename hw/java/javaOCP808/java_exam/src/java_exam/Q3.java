package java_exam;

public class Q3 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String string= "A";
		String test= "a";
		switch (string) {
		case "a" : 
			System.out.println("simaple A");
		default:
			System.out.println("default");
		case "A" : 
			System.out.println("Capital A");
		}
		System.out.println();
		switch (test) {
		case "a" : 
			System.out.println("simaple A");
		default:
			System.out.println("default");
		case "A" : 
			System.out.println("Capital A");
		}
	}
}
