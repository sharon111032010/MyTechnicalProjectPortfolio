package java_exam;

public class _21 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int sum=0;
		int xVal;
		for (xVal = 0; xVal <=5; xVal++) {
			sum+=xVal;
			System.out.println(xVal+","+sum);
		}
		//因為xVal是後加 然後不符合條件在結束
		System.out.println(xVal+","+sum);
	}

}
