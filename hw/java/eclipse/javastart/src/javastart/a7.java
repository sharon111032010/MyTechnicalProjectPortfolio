package javastart;
import javastart.house;
public class a7 {

	public static void main(String[] args) {
		house home = new house();
		people mary = new people();
//		people sharon=new people(11);
		people make = new people();
		people A0= new people();
		people A1= new people(11);
		people A2= new people(22,22);
		people A3= new people(33,33,33);
		people A4= new people(44,44,44,44);
		people.showNum();
		A1.people();
		A1=null;
		System.out.println("被清除的："+A1);
		System.out.println(A1);
		//A1.eat();//叫不出來歐～
//		mary.eyes=4;//直接存取 較快？ 容易出錯
//		make.nose=2;
		mary.set(1, 1, 1, 1);
		mary.eat();
		make.sleep();
		mary.show();
		mary.nose(9);
//		home.show();
//		home.set(3, -2, 5);
		
		
;
	}

}
