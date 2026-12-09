/****************
 * mothod方法建立與使用練習
 * 9.18
 * */
package javastart;
public class a6_4 {
//存在變數
	public static void main(String[] args) {
		System.out.print("*");	
		System.out.print("*");	
		System.out.print("*");	
		System.out.print("*");	
		System.out.print("*");
		System.out.println("*");
		System.out.println("--------divide--print&for--");
		for (int i =0;i<=5;i++) {
			System.out.print("*");
		}System.out.println();
		
		for (int i =0;i<=5;i++) {
			System.out.print("*");
		}System.out.println();
		
		for (int i =0;i<=5;i++) {
			System.out.print("*");
		}System.out.println();
		
		for (int i =0;i<=5;i++) {
			System.out.print("*");
		}System.out.println();
		System.out.println("--------divide--mothod----");
		star();
		star();
		star();
		star();
		star();
		System.out.println("\n--------mothod--有引數-----");
		starN(20);
		System.out.println("--------mothod--有２引數---");
		starS(3,5);
		System.out.println("--------mothod--有回傳值---");
		starRt(3,5);
		System.out.println("---mothod--印出回傳值---------");
		//回傳值若要用要記得存起來
		System.out.println("starRt 回傳值為行數："+starRt(3,5));
		
		System.out.println("--------mothod--有回傳值double---");
		//回傳值若要用要記得存起來
		System.out.println("starRt 回傳值為行數："+starDRt(3,5));
		System.out.println("--------mothod--Array---");
		
		int a[]= {5,4,3,4,7,3,8};
		int b[][]= {{45,35,35},
					{7,45,62,67,424},
					{56,3}};
		array(a);
		System.out.println("--------mothod--ArrayTwo---");
		System.out.print(arrayTwo(b)+"為b陣列的位址");
	}
	//main
	public static int[][] arrayTwo(int A[][]) {
		for (int i = 0; i < A.length; i++) {
			for (int j = 0 ;j<A[i].length;j++) {
				System.out.print("a["+i+"]["+j+"]= "+A[i][j]+" ");
			}
			System.out.println();
		}
		return A;
	}
	//列印二維陣列
	public static void star() {
		System.out.print("*");
	}
	//無回傳 ＆ 無引數
	public static void starN(int n) {
		for (int i =0;i<=n;i++) {
			System.out.print("*");
		}System.out.println();//for
	
	}
	//starN 無回傳 ＆ 有引數
	public static void starS(int n,int k ) {
		for (int i =0;i<=n;i++) {
			for (int j =0;j<=k;j++)
				System.out.print("*");
			System.out.println();
		}System.out.println();//for 
	}
	//starS 無回傳 ＆ 有2引數
	public static int starRt(int n,int k ) {
		for (int i =0;i<=n;i++) {
			for (int j =0;j<=k;j++)
				System.out.print("*");
			System.out.println();
		}System.out.println();//for 
		return n;
	}
	//starRt 有回傳 ＆ ２個引數
	public static double starDRt(int n,int k ) {
		for (int i =0;i<=n;i++) {
			for (int j =0;j<=k;j++)
				System.out.print("*");
			System.out.println();
		}System.out.println();//for
		return (int)n;//int 可加可不加 會自動轉型
	}
	//starRt 有回傳 ＆ ２個引數
	public static int[] array(int []A) {
		for (int i =0;i<A.length;i++) {
			System.out.print("a["+i+"]"+A[i]);
			System.out.println();
		}System.out.println();//for
		return A;
	}
	
}//a6_4 class