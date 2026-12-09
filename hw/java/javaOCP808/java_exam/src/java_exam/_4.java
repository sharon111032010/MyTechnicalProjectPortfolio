package java_exam;

public class _4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int price=1000;
		int qty = 2 ;
		String grade="2";
		double discount = 0.0;
		switch (grade) {
		case "1":
			discount=price*0.1;
			break;
		case "2":
			discount=price*0.5;
			//continue;
		default:
			System.out.println("thank you !");
		}
		System.out.println(discount);
	}


}
