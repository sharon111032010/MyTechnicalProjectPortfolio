package javanew;
public class CCircle {
	private static double pi=3.14;
	private double radius;
	public CCircle(double r) {
		// TODO Auto-generated constructor stub
		this.radius=r;
		System.out.println("1.dad countcent , pi="+pi+"radius"+radius);
	}
	public void show() {
		double area=radius*radius*pi;
		System.out.println("dad show ");
	}
	public static void main(String arr[]) {
	//傅類別的型態變數 可限制子類別 無法使用子類別 增新的方法和變數 只可以改寫
	}
}

