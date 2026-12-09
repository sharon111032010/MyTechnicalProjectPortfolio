package javaProgram;

public class ex11_4 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		System.out.println(
		( new CCone() {
			
			double base_area() {
				return this.pi*(this.radius*this.radius);
			}
			
		}	
				).base_area()
				);
	}

}
