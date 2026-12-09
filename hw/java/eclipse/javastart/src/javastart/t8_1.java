package javastart;

import java.io.IOException;

public class t8_1 {

	public static void main(String[] args) throws IOException {
		Loto loto = new Loto();
		loto.produce();
		new Loto().produce();
		new Loto().choose();
		
	}

}
