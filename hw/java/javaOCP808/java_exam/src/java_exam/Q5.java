package java_exam;

public class Q5 {
	static String arr[][]= {{"A","B","C"},
					 {"L","M","N","O"},
					 {"I","J"}};
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		doPringA(arr);
		System.out.println();
		doPringB(arr);
		System.out.println();
		doPringC(arr);
		System.out.println();
		doPringD(arr);
	}
	
	private static void doPringA(String[][] arr) {
		// TODO Auto-generated method stub
		int i =0 ; 
		for (String[] sub:arr) {
			int j =sub.length -1;
			for (String str : sub) {
//				System.out.print(str[j]);// str是字串 不是陣列
				System.out.print("null ");
				i++;
			}
		}
	}

	private static void doPringB(String[][] arr) {
		// TODO Auto-generated method stub
		for (int i = 0; i < arr.length; i++) {//跑三次 => 三列
			int j = arr[i].length-1;// 此行長度減1=> 最後一位
			System.out.print(arr[i][j]);
		}
	}

	private static void doPringC(String[][] arr) {
//		int i = 0 ;
//		for (String[] sub : arr[][]) { //arr[][] => 寫錯拉！
//			int j = sub.length;
//			System.out.print(arr[i][j]);
//			i++;
//		}
		System.out.print("null");
	}

	private static void doPringD(String[][] arr) {
		// TODO Auto-generated method stub
		for (int i = 0; i < arr.length; i++) {//跑三次 => 三列
			int j = arr[i].length-1;// 此行長度減1=> 最後一位
			System.out.print(arr[i][j]);
			i++;//又再加一 => 少一次
		}
	}

}
