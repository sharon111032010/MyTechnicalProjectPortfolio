package javaProgram;

class CCone {
	public static double pi=3.14;
	public int radius = 0;
	public int height = 0;
	
	public CCone() {
	// TODO Auto-generated constructor stub
		this.radius=5;
		this.height=10;
	}
		
	public  CCone(int r , int h) {
		this.radius=r;
		this.height=h;
	}
	public void show() {
		System.out.println(this.radius);
		System.out.println(this.height);
	}
	public double volume() {
		return ((this.radius * this.radius)*pi*height)/3;
	}
}
