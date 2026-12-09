package javastart;
/**
 * 員工金額賺錢比較
 */

public class a6_5 {
	public static void main(String [] args) {
		int price[]= {10,20,50,30};
		int peopleNum[][]= {{100,200,500,50},
							{400,50,400,300},
							{100,450,500,300}};
		int sum=0,max=0,work=0;
		
		for(int i = 0 ; i<peopleNum.length;i++) {
			System.out.println();
			for (int j = 0;j<peopleNum[i].length;j++) {
				 int a = price[i]*peopleNum[i][j];
				 sum+=a;
				 System.out.println("第"+(j+1)+"個總價格為："+a+" 目前累積金額為："+sum);
				 
			}
			if(sum>max) {
				max=sum;
				work=i;
			}
			sum=0;
		}
		System.out.print("最多錢的是work"+work+" 金額為："+max);
		
	}

}
