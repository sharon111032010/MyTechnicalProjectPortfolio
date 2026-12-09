package try1;


public class dad{
	protected int 現金;
	protected int 跑車;
	protected int 豪宅;
	protected int 土地=2;

	public dad() {
		this(1111);
		
		現金=300000000;
		跑車=2;
		豪宅=3;
		System.out.println("0.孫朋建構元()，現金="+現金+" 跑車="+跑車+" 豪宅="+豪宅);
	}
	public dad(int n){
	
		豪宅=n;
		System.out.println("1.孫朋建構元(int),現金="+現金+" 跑車="+跑車+" 豪宅="+豪宅+" 土地="+土地);		
	}
	
	public void 電影(String name) {
		System.out.print(name+"演電影");
	}
	public void 主持(String name) {
		System.out.print(name+"主持2分之一強");
	}
	
	
}
