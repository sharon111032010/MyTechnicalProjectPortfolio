package java_exam;

interface Exportable{
	void export();
}
class Tool implements Exportable{
	public void export() {
		System.out.println("Tool::export");
	}
}
public class _15 extends Tool{
//	改寫要比父類別的權限大
//	void export() { 
//		System.out.println("RTool::export");
//	}
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Tool aTool = new _15();
		Tool bTool = new Tool();
		callexport(aTool);
	}
	private static void callexport(Exportable ex) {
		// TODO Auto-generated method stub
		ex.export();
	}

}
