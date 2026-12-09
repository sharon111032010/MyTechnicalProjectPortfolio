package javanew;
 /***************
/*樂透組
 *8.28
 *@sharon
 *輸入樂透組數 然後印出且按大到小排序 
 *樂透一組有六個數範圍為1~49 數字不重複
 **************/
import java.io.*;
import java.util.*;
public class t6_2{
    public static void main(String list[]) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        System.out.print("請輸入樂透組別:");
        int number = Integer.parseInt(br.readLine());
            int lis[];//樂透數
            int list_1[];//限制範圍
        for (int j=1;j<=number;j++){        

            list_1=new int[6];
            lis=new int[49];
            //int list_2[]= new int[6];
            
            for (int i=1;i<=49;i++)//for 為陣列49數的範圍  限制數字不重複
                lis[i-1]=i;

            for (int o=1;o<=6;o++){//for 為存入list_1一組樂透數
                int a =(int)(Math.random()*49+1);
                list_1[o-1]=lis[a-1];
            }
            int max=list_1[0],min=list_1[0];
            for (int i=0;i<6;i++){
                for (int o=0;o<5-i;o++){
                    if (list_1[o]<list_1[o+1]){
                        min=list_1[o];
                        list_1[o]=list_1[o+1];
                        list_1[o+1]=min;
                    }
                }
            }
            

            System.out.print("第"+j+"組：");
            for(int i=0;i<=5;i++)
                System.out.print(list_1[i]+" ");
            System.out.println();

            System.out.print("第"+j+"組：");
            for(int i=5;i>=0;i--)
                System.out.print(list_1[i]+" ");
            System.out.println();

        }//number的for
            

       }//main

       

}//class

