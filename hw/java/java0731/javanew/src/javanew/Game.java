package javanew;

import java.io.BufferedReader;
import java.io.InputStreamReader;

public class Game extends Loto{
	BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
	public Game() {
		// TODO Auto-generated constructor stub
		super();// 空的歐 
		System.out.println("game 建構元");
	}
	public void gestPassword() {
		System.out.println("password playing");
	}
}
