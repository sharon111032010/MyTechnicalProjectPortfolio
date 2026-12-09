package javaProgram;

class Drive {
	private int capacity = 0;
	private String ITF = "" ;
	
	public Drive() {
		this.capacity = 120;
		this.ITF = "SATA" ;
	}
	public  Drive(int c , String itf) {
		this.capacity=c;
		this.ITF=itf;
	}
	public void show() {
		System.out.println("Capacity "+capacity);;
		System.out.println("Interface "+ITF);
	}
}
