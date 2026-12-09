package java_exam;

public class _99 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		String [][] arr = {{"A","B","C"},{"D","E"}};
		for (int i = 0; i < arr.length; i++) {
			for (int j = 0; j < arr[i].length; j++) {
				System.out.print(arr[i][j]+" ");
				if (arr[i][j].equals("B")) {
					continue;//只跳掉第14行
				}
					System.out.println("ldkfj");
			}
		}

	}

}
