package javanew;
import java.io.*;
public class t5_3
{
    public static void main(String lis[]) throws IOException{        
        for(int i=1;i<=10;i++){
            for (int j=10;j>i;j--)
                System.out.print(" ");
            for (int j=1;j<i;j++)
                System.out.print("*");
            System.out.println();
        }//for

        for (int i=1;i<=10;i++){
            for(int j=1;j<i;j++)
                System.out.print(" ");
            //System.out.println("*");    
            for(int j=10;j>i;j--)
                System.out.print("*");
            System.out.println();
        }//for

        for (int i=1;i<=10;i++){
            for (int j=1;j<=i;j++)
                System.out.print("*");    
            System.out.println();
        }//for

        for (int i=1;i<=10;i++){
            for (int j=10;j>i;j--)
                System.out.print("*");
            System.out.println();
        }//for



    }//main


}//class
