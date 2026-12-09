package javastart;
class dad {
	private int money;
	private int house;
	private int car;
//	dad(int i ,int j,int k){
//		this.money=i;
//		this.house=j;
//		this.car=k;
//		System.out.print("生成dad物件\n間接 ");
//		this.show();
//	}
	void beLeader() {
		System.out.println("使用beLeader方法");
	}
	void bePeople() {
		System.out.println("使用bePeople方法");
	}
	void show() {
		System.out.println("使用show方法：money:"+money+" house:"+house+" car:"+car);;
	}
	
}

class son extends dad{
	private int computer;
//	son(int i ){
//		this.computer=i;
//	}
	void jump() {

		System.out.println("使用jump方法");
	}
}
class a9{
	public static void main(String a[]) {
		dad mike= new dad();
		mike.beLeader();
		son mary =new son();
		mary.beLeader();
		
	}
}

