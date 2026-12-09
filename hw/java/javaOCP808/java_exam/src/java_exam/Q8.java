package java_exam;

public class Q8 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Q8 t = new Q8();
		try {
			t.doPrint();
			System.out.println("lsfls");
			t.doList();
			
		} catch (Exception e2) {
			// TODO: handle exception
			System.out.println("Caught"+e2);
		}

	}

	public void doList() {
		// TODO Auto-generated method stub
		throw new Error("Error");
		
	}

	public void doPrint() {
		// TODO Auto-generated method stub
		throw new RuntimeException("Exception");
		
	}

}
