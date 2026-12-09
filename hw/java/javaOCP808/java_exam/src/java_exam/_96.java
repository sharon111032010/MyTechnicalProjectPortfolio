package java_exam;

public class _96 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		int data[]= {2021,2013,2014,2015,2014};
		int key =2014;
		int count=0;
		for (int e : data) {
			System.out.println(e);
			if (e!=key) {
				count++;
				System.out.println("fkjsdlf"+e+" "+count);
				continue;//必須在最下面一行
			}
		}			

	}

}
