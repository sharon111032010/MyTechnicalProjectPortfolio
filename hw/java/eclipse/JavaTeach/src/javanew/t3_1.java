/**************
  *使用者輸入
  *8.12.2022
  *@sharon
***************/
package javanew;
import java.io.*;
public class t3_1
{
    public static void main(String[] a) throws IOException//有可能輸入異常
    {
        //InputStreamReader isr=new InputStreamRead(System.in);
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in));

        System.out.print("0.請輸入姓名");
        String name=br.readLine();
        System.out.println("name: "+name);

        System.out.print("1l請輸入國文成績: ");
        String Ch=br.readLine();
        System.out.println("國文成績: "+Ch);
    }

}
