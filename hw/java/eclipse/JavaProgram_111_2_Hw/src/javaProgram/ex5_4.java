package javaProgram;
public class ex5_4 {
	public static void main(String[] args) {
		int toto=0;
		// TODO Auto-generated method stub
		int D[][][] ={
				{{35, 10}, {130}, {90}},  // 第1天
				{{30, 25}, {85}, {75}},  // 第2天
				{{55}, {100}, {80, 45}}
			}; // 第3天
		for (int i = 0;i<D.length;i++) {
			 for (int j =0;j<D[i].length;j++) {
				 for (int k =0;k<D[i][j].length;k++) {
					System.out.print(" "+D[i][j][k]);
				 	toto+=D[i][j][k];
				 	}
			 }
			 System.out.println();
		 }
		System.out.println();
		for (int i = 0;i<D.length;i++) {
			System.out.print("第 "+(i+1)+" 天花費 ");
			int num=0;
			 for (int j =0;j<D[i].length;j++) {
				 
				 for (int k =0;k<D[i][j].length;k++)
					 num+=D[i][j][k];
			 }
			 System.out.println(num+" 元");
		 }
		System.out.println("\n三天共花費 "+toto+" 元");
		
	}

}
