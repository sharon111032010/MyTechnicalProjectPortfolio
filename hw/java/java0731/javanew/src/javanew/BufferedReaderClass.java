package javanew;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;


public class BufferedReaderClass {

	public static void main(String[] args) throws NumberFormatException, IOException  {
		// TODO Auto-generated method stub
		BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
		System.out.print("input count:");
		int count = Integer.parseInt(bufferedReader.readLine());
		System.out.println(count);
		String arr[]=new String[count];
		for (int i = 0; i < arr.length; i++) {
			System.out.print("科目名聲：");
			arr[i]=bufferedReader.readLine();
		}
	
			

	}

}
