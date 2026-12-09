package javaProgram;
public class ex7_4 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Cman cman= new Cman();
		cman.set_man("Tom");
		cman.set_man(175);
		cman.set_man("Ben", 168);
		cman.show();
	}
}
class Cman{
    private String name;
    private int height;
	void set_man(String n, int h) {
		this.name=n;
		this.height=h;
	}
	void set_man(String n) {
		this.name=n;
	}
	void set_man(int h) {
		this.height=h;
	}
	void show() {
		System.out.println("name "+this.name+" height "+this.height);
	}
}
