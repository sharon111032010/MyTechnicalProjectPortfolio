package javanew;
import java.io.*;
public class t5_6{ 
    public static void main(String lis[])throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        System.out.print("輸入運算符號");
        String str =br.readLine() ;//str為運算符號
        System.out.print("輸入a: ");
        int a =Integer.parseInt(br.readLine()) ;//a為運算值
        System.out.print("輸入b: ");
        int b =Integer.parseInt(br.readLine()) ;//b為運算值
        switch(str){
            case("+"):
                System.out.println(a+"+"+b+"="+(a+b));
                break;
            default:
                System.out.println(str+"無此運算符號");
                break;//break 為
            case("-"):
                System.out.println(a+"-"+b+"="+(a-b));
                break;
            case("*"):
                System.out.println(a+"*"+b+"="+(a*b));
                break;
            case("/"):
                System.out.println(a+"/"+b+"="+(a/b));
                break;
        }//switch
        System.out.println("end");

    }//main
}//class        
        
