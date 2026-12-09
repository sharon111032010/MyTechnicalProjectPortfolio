package java_exam;

class Cake{
	int model;
	String flayor ;
	
	Cake() {
		// TODO Auto-generated constructor stub
		model=0;
		flayor="Unknown";
	}
}

public class Q11 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Cake cake = new Cake();
		System.out.println(cake.model+" "+cake.flayor);
		cake=bake1(cake);
		System.out.println(cake.model+" "+cake.flayor);
		bake2(cake);//不知道為啥不能存取
		System.out.println(cake.model+" "+cake.flayor);
	}

	public static Cake bake1(Cake cake2) {
		// TODO Auto-generated method stub
		cake2.flayor="Srawberry";
		cake2.model=1200;
		return cake2;
	}

	private static Cake bake2(Cake cake) {
		// TODO Auto-generated method stub
		cake.flayor="Chocolate";
		cake.model=1230;
		return cake;
	}
}
