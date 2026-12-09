package e_tutor;


public class matrix {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
//		System.out.println(method(5));
		method(5);
	}
	public static int  method(int number){
		for (int i =number-1; i >=1; i--) {
			number=number*i;
		}
		System.out.println(number);
		return number;
	}

}
