package javaProgram;
public class ex7_2 {
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Ccomputer com1 = new Ccomputer();
		Ccomputer com2 = new Ccomputer();
		com1.cpu="i7-8700";
		com1.gpu="1660";
		com1.ram=8;
		com2.cpu="i5-12400";
		com2.gpu="2060";
		com2.ram=16;
		System.out.print("com1 cpu: "+com1.cpu+" gpu: ");
		System.out.println(com1.gpu+" ram: "+com1.ram);
		System.out.print("com2 cpu: "+com2.cpu+" gpu: ");
		System.out.println(com2.gpu+" ram: "+com2.ram);
	}
}
class Ccomputer{
    String cpu;
    String gpu;
    int ram;}

