package javanew;
import java.io.*;
public class t3_2{
    public static void main(String list[]) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int ans= (int)(Math.random()*10+1),number;
        do{
            System.out.print("請猜1~10的數字");
             number=Integer.parseInt(br.readLine());
             if (ans==number)
                 System.out.print("答對！");
             else if (ans>number)
                 System.out.print("太小摟～");
             else if (ans<number)
                 System.out.print("太大摟～");
             
        }while(ans!=number);

    }
}
