package javaProgram;

abstract class CContact_lens {
	protected double diameter = 0;//直徑
	protected double base_curve = 0;//度數
	protected String diopters = "";//弧度
	//設值
	public void setValue(double dia , double bc,String d) {
		this.diameter = dia;
		this.base_curve =bc;
		this.diopters=d;
	}
	public abstract void show() ;// 只定義函數名稱的 抽象函數
}
