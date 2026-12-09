package javaProgram;
public class CLens extends CContact_lens{
	
	protected String EXP = "";
	
	public  CLens() {
		// TODO Auto-generated method stub
		super.setValue(12,8.0,"-2.00");
		this.EXP="2023/3/15";
	}
	public  CLens(String exp, double dia, double bc, String d) {
		super.setValue(dia, bc, d);
		this.EXP=exp;
	}
	public void show() {
		// TODO Auto-generated method stub
		System.out.println("DIA "+this.diameter);
		System.out.println("B.C "+this.base_curve);
		System.out.println("D "+this.diopters);
		System.out.println("EXP"+this.EXP);	
	}
}
