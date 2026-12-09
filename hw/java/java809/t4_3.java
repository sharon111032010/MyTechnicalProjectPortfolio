package javanew;
import java.io.*;
public class t4_3{
    public static void main(String list[])throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int b,a;
        do{
        System.out.print("請輸入分數:");
        b=Integer.parseInt(br.readLine());
        a=b/10;
        }while(b<0||b>100);
        switch(a) {
            case 10:
                System.out.println("A");
                break;
            case 9:
                System.out.println("A");
                break;
            case 8:
                System.out.println("B");
                break;
            case 7:
                System.out.println("C");
                break;
            case 6:
                System.out.println("D");
                break;
            default:
                System.out.println("E");
                break;
                
        }//switch
        System.out.println("程式結束");
        


    }//main
}//class
