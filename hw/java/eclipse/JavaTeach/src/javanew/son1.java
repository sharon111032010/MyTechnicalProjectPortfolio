package javanew;


public class son1 extends try1.dad
{
	protected int 電腦;
	
	public son1() {
		電腦=1;
		土地=土地-1;
		System.out.println("0.安佐建構元(),現金="+現金+" 跑車="+跑車+" 豪宅="+豪宅+" 電腦="+電腦+" 土地="+土地);
	}
	public son1(int m) {
		super(m);
		電腦=m;
		System.out.println("1.安佐建構元(int),現金="+現金+"跑車= "+跑車+"豪宅= "+豪宅+"電腦= "+電腦);
	}
	public void 開玩笑() {
		System.out.println("安佐開玩笑");
	}
	
	
}
