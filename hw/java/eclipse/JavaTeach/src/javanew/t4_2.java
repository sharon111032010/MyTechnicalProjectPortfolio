package javanew;
import java.io.*;
public class t4_2
{
    public static void main(String[] lis) throws IOException
    {
        BufferedReader br = new BufferedReader( new InputStreamReader(System.in));
        System.out.print("請輸入上班時間:");
        String a = br.readLine(); 
        int start = Integer.parseInt(a);
        int end =0 ;
        while (start<=0 || start>24)
        {
            System.out.print("請重新輸入上班時間：");
            a= br.readLine();
            start = Integer.parseInt(a);
        }
        
        System.out.print("請輸入下班時間：");
        a= br.readLine();
        end = Integer.parseInt(a);

        while ( end<0 || end<=start || end >24)
        {
            System.out.print("請重新輸入下班時間：");
            a = br.readLine();
            end = Integer.parseInt(a);
        }

        for (int i=start;i<=end;i=i+1)
        {
            System.out.println(i+". 上班！"); 

        }






    }


}
