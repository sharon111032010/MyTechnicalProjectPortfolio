package javastart;

public class house {
	int length=100;
	int width = 200;
	int floor =200;
	
	void gym () {
		System.out.println("來去健身摟");
	}
	void swimmingPool () {
		System.out.println("swimming~~~");
	}
	void show() {//間接存取 安全 較慢
		System.out.print("length= "+length+" width= "+width+" floor= "+floor);
		System.out.println();
	}
	void set(int a,int b ,int c) {//將這個方法會印出兩次的資料成員
		if (a<0||b<0||c<0) {
			System.out.print("資料成員不可為負數\n");
		}
		else {
			this.length=a;
			this.width=b;
			this.floor=c;
			this.show();//取用house的show的方法
			show();//取用此方法
		}
	}

}
