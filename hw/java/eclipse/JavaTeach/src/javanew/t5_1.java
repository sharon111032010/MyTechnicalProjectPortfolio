package javanew;
import java.io.*;
    public class t5_1
{
        public static void main(String lis[])
        {
            int a=0,sum=0,i=1;

            for (i=1;i<=100;i=i+1)
            {
                System.out.print(i+" ");
                if (i%2==0 || i%3==0)
                {
                    a+=1;
                    sum+=i;
                }
                
            }
            /*
            while (i<=100)
            {
                System.out.print(i+" ");
                if (i%2==0 || i%3==0)
                {
                    a+=1;
                    sum+=i;
                }
                i+=1;
            }
            */
           /* 
            do
            {
                System.out.print(i+" ");
                if (i%2==0 || i%3==0)
                {
                    a+=1;
                    sum+=i;
                }
                i+=1;
            } while (i<=100)
            */
            System.out.println("\n2和3的倍數個數："+a+" 總和為："+sum);
            
        }

}


     
