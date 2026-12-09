package javastart;

import java.time.LocalDate;

public class a3 {
	public static void main(String[]args) {
		LocalDate date = LocalDate.of(2012,1,30);
		System.out.println(date.plusDays(10));
		System.out.print(date);	
		
	}
}