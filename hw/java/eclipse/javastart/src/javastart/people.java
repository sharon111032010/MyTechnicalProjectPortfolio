package javastart;

public class people {
	private int eyes=2;//無法直接存取
	private int ears=2;
	private int mouth=1;
	private int nose=1;
	private static int num;
	
	void people(){//一般方法
		System.out.println("我不是建構元");
	}
 	public people() {//預設 建構元
		this.eyes=2;
		this.ears=2;
		this.mouth=1;
		this.nose=1;
		System.out.print("0.建構元設定初始值,間接");
		this.show();
		num++;
	}
	public people(int eyes ) {// 建構元
		this.eyes=eyes;
		this.ears=2;
		this.mouth=1;
		this.nose=1;
		System.out.print("1.建構元設定eyes初始值,間接");
		this.show();
		num++;
	}
	public people(int eyes ,int ears) {// 建構元
		this.eyes=eyes;
		this.ears=ears;
		this.mouth=1;
		this.nose=1;
		System.out.print("2.建構元設定eyes、ears初始值,間接");
		this.show();
		num++;
	}
	public people(int eyes ,int ears,int mouth) {// 建構元
		this.eyes=eyes;
		this.ears=ears;
		this.mouth=mouth;
		this.nose=1;
		System.out.print("3.建構元設定eyes、ears、mouth初始值,間接");
		this.show();
		num++;
	}
	public people(int eyes ,int ears,int mouth,int nose) {// 建構元
		this.eyes=eyes;
		this.ears=ears;
		this.mouth=mouth;
		this.nose=nose;
		System.out.print("4.建構元設定eyes、ears、mouth、nose初始值,間接");
		this.show();
		num++;
	}
	static void showNum() {
		System.out.println("共有"+num+"個物件");
	}
	void eat() {//方法
		System.out.println("使用eat方法");
	}
	void sleep() {//方法
		System.out.println("使用sleep方法");
	}
	void show() {//查看資料成員
		System.out.print("使用show方法：eyes= "+eyes+" ears= "+ears+" mouth= "+mouth+" nose= "+nose);
		System.out.println();
	}
	void set(int a,int b ,int c,int d) {//間接存取 安全 較慢 
		if (a<0||b<0||c<0||d<0) {
			System.out.print("資料成員不可為負數");
		}
		else {
			this.eyes=a;
			this.ears=b;
			this.mouth=c;
			this.nose=d;
			System.out.print("修改資料成員,間接");
			this.show();//取用house的show的方法
		}
	}
	void nose(int a) {//了解this
		int nose=1000000000;
		nose=a;
		this.nose=333333333;
		System.out.print("{\n修改資料成員nose,間接");
		this.show();//會發現資料成員的nose＝this.nose的33333333
		System.out.print("沒有this的nose會是引數a:"+nose+"\n}\n");//沒有this的nose會是引數a
	}


}
