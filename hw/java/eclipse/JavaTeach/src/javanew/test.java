package javanew;
public class test{
    public static void main(String list[]){
        diff21 di=new diff21(30);
        
    }



	public  int diff21(int n) {
	  int a=0;
	  if(n>=0) {
	    a=21-n;
	  }else if (n>21){
	    a=n-21;
	    a=-a*2;
	  }
	  return a;
	}
}