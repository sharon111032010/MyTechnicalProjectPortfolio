package javaProgram;
public class ex7_3 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Cold cold = new Cold();
		cold.set_value(1, 20);
		cold.show();
		
	}
}
class Cold{
	int num, age;
	void set_value(int n, int a) {
		// TODO Auto-generated method stub
		this.num=n;
		this.age=a;
	}
	void show() {
		System.out.println("number "+this.num+" age "+this.age);
	}
}