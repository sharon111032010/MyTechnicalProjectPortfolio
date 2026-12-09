package javaProgram;
public class ex11_2 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		CCone CCone_obj= new CCone();
		CCone_obj.show();
		System.out.println( CCone_obj.volume());}
	static class CCone {
		private static double pi=3.14;
		private int radius = 0;
		private int height = 0;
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
}
