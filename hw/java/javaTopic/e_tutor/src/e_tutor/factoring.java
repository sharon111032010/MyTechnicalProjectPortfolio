package e_tutor;

import java.util.ArrayList;

public class factoring {
/*
 * 直因數分解
 * */
	public static void main(String[] args) {
		// TODO Auto-generated method stub
//		System.out.println(factor(12));
//		System.out.println(is_prime(12));
		ArrayList arr=factorization(24);

//		System.out.println(factorization(12));
//		System.out.println(is_prime(factor(2)));
//		System.out.println(getPrime(12));
	}
	//回傳所以因數
	private static ArrayList<String> factor(int number) {
		// TODO Auto-generated method stub
		// TODO Auto-generated method stub
		ArrayList<String> arr=new ArrayList<String>();
		for (int i = 2 ; i<number;i++) {
			if (number%i==0)
				arr.add(i+"");
		}
		return arr;
	}
	//是否是質數
	private static boolean is_prime(ArrayList<String> number) {
		if (number.size()==0)
			return true;
		return false;
	}
	//回傳此數的質數
	public static ArrayList<String> getPrime(int number) {
		ArrayList<String> arr=new ArrayList<String>();
		for (int i = 2; i < factor(number).size(); i++) {
			if (is_prime(factor(i))) {
//				System.out.println(i);
				arr.add(i+"");
			}
		}
		return arr;
	}
	//回傳直因數分解
	private static ArrayList<String> factorization (int number) {
		ArrayList<String> arr= getPrime(number);
		ArrayList<String> outArray=new ArrayList<String>();
		int tamp = number;
		for(int i = 0 ;i<arr.size();i++) {
			int num = Integer.parseInt(arr.get(i));//因數
			int n =0;
			while (tamp%num==0 ) {
				tamp/=num;
				outArray.add(arr.get(i));
				n++;
			}
		}
		for(int i = 0 ; i<outArray.size();i++) {
			System.out.print(outArray.get(i));
			if (i!=outArray.size()-1)
				System.out.print("*");
		}
		return outArray;
	}

	
	
	
	
	
	public boolean prime(int number){
		if (is_prime(factor(number))) {
			return true;
		}
		return false;
	}
//
//	private static ArrayList<String> tttt(int number) {
//		// TODO Auto-generated method stub
//		ArrayList<String> arr=factor(number);
//		int count =0;
//		ArrayList<String> arrReturn=new ArrayList<String>();
//		for(int i = 1;i<=arr.size();i++) {
//			for(int j = 1 ;j <i ;j++) {
//				if (Integer.parseInt(arr.get(i))%j==0)
//					count++;
//			}
//			if (count==0)
//				arrReturn.add(arr.get(i));
//		}
//		return arrReturn ;
//	}
	

}
