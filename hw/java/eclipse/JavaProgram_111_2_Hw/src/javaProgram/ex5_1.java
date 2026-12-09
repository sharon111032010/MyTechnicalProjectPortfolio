package javaProgram;
public class ex5_1 {
	public static void main(String[] args) {
		int A[]={31, 22, 65, 10, 83, 76};
		int count=0 , maxr=A[0],maxd=A[0];
		System.out.print("陣列 A 內容: ");
		for (int i=0;A.length>i;i++)
			System.out.print(A[i]+" ");
		System.out.println();
		for(int i =0;i<A.length;i++) {
			if(A[i]%2==0) {
				count++;
				if (A[i]>maxd) {
					maxd=A[i];
				}
			}else {
				if (A[i]>maxr) {
					maxr=A[i];
				}
			}
		}
		System.out.print("奇數有："+count+"個 偶數有："+(A.length-count)+"個\n");
		System.out.print("最大奇數為："+maxr);
		System.out.println(" 最大偶數為："+maxd);
	}
}
