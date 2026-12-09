package javanew;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.lang.reflect.Array;
import java.util.Arrays;

public class UserInputLoto {

	public static void main(String[] args) throws NumberFormatException, IOException {
		int num[] = new int[6];
			int a=0;
		BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
		for (int i = 49; i < num.length+49; i++) {
			num[i-49]=i+1;
		}
		for (int i = 0; i < num.length; i++) {
			System.out.print("please insput loto number "+(i+1)+" ？：");
			num[i] = Integer.parseInt(bufferedReader.readLine());
			for (int j : num) {
				if (num[i]==j)
					a++;
			}
//			method
			if (a>=2) {
				i--;
				a=0;
				System.out.println("input error , have same number");
			}else {
				a=0;
			}
			if (num[i]<0 || num[i]>49) {
				i--;	
				System.out.println("input error");
			}
			/***
			 * this is other way to check numbers have same ?
			while(num[0]==num[1]) {
				i--;	
				System.out.println("1.input error , have same number");
				break;
			}while (num[0]==num[2] ||num[1]==num[2]) {
				i--;	
				System.out.println("2.input error , have same number");
				break;
			}while (num[0]==num[3] ||num[1]==num[3] || num[2]==num[3]) {
				i--;	
				System.out.println("3.input error , have same number");
				break;
			}while (num[0]==num[4] ||num[1]==num[4] || num[2]==num[4] || num[3]==num[4]) {
				i--;	
				System.out.println("4.input error , have same number");
				break;
			}while (num[0]==num[5] ||num[1]==num[5] || num[2]==num[5] || num[3]==num[5] || num[4]==num[5]) {
				i--;	
				System.out.println("5.input error , have same number");
				break;
			}
			***/
		}
		//System.out.println(Arrays.toString(userInputLotoNumber));
	}

}
