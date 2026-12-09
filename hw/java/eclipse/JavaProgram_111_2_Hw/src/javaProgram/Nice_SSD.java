package javaProgram;

public class Nice_SSD extends Drive {
	private double price = 0;
	public Nice_SSD(double p,int c , String itf) {
		// TODO Auto-generated constructor stub
		super(c,itf);
		this.price=p;
	}
	public void show() {
		super.show();
		System.out.println("Price "+ this.price);
	}
}
