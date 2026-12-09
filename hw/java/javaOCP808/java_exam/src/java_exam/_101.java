package java_exam;
public class _101 {
	private char var;
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		char var1='a';
		char var2=var1;
		var2='e';
		//char不會只相機液體位置
		_101 obj1=new _101();
		_101 obj2=obj1;
		obj1.var='o';
		obj2.var='i';
		System.out.println(var1);
		System.out.println(var2);
		System.out.println(obj1.var);
		System.out.println(obj2.var);
	}

}
