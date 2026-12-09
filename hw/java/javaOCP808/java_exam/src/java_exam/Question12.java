package java_exam;

public class Question12 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String ta = "A ";
		ta =  ta.concat("B ");//連接 串接
		String tb = "C ";
		ta=ta.concat(tb);
//		System.out.println(ta);
		ta.replace('C','D');//替代 但是要接回傳值
//		System.out.println(ta);
//		String teString= ta.replace('A','F');
//		System.out.println(teString);
//		System.out.println(ta);
		ta= ta.concat(tb);
		System.out.println(ta);
	}
}
