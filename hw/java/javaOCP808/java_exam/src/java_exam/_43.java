package java_exam;

class Vehicle{
	int x;
	public Vehicle() {
		// TODO Auto-generated constructor stub
		this(10);
	}
	public Vehicle(int x) {
		// TODO Auto-generated constructor stub
		this.x=x;
	}
}
class Car extends Vehicle{
	int y ;
	public Car() {
		// TODO Auto-generated constructor stub
		super(10);
	}
	public Car(int y) {
		super(y);
		this.y=y;
	}
	public String toString() {
		return super.x+":"+this.y;
	}
}

public class _43 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Vehicle y=new Car(20);
		System.out.println(y);
	}

}