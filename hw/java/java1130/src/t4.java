/*
 *i/o 
 *Scanner 使用
 *輸入（較簡單
 * */
//public package 
public class t4{
    public static void main (String arr[]) throws java.io.IOException{
        //建立Scanner 列別的物件實例
        java.util.Scanner keyin = new java.util.Scanner(System.in);
        System.out.print("input your name ");
        String name = keyin.next();//讀取輸入並存入name裡
        System.out.println("your name is "+name);
    }
}
