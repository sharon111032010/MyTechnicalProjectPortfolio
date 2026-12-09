package javanew;
/***************
/*樂透組
 *8.28
 *@sharon
 *輸入樂透組數 然後印出 
 *樂透一組有六個數範圍為1~49 數字不重複
 ＊不使用Array存 使用比較方法做.....
 **************/
import java.io.*;
public class t6_2_1{
    public static void main(String list[]) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        System.out.print("請輸入樂透組別:");
        int number = Integer.parseInt(br.readLine());
            int lis[];//樂透數
            int list_1[];//限制範圍
        for (int j=1;j<=number;j++){        

            lis=new int[49];

            for (int o=1;o<=6;o++){//for 為存入list_1一組樂透數
                int a =(int)(Math.random()*49+1);
                lis[o-1]=a;
            }
            for(int i=0;i<=5;i++){
                for(int o=0;o<=5;o++){
                    while(lis[i]==lis[o]){
                        int a =(int)(Math.random()*49+1);
                        lis[i]=a;
                    }
                }
            }

            System.out.print("第"+j+"組：");
            for(int i=0;i<=5;i++)
                System.out.print(lis[i]+" ");
            System.out.println();


        }//number的for
            

       }//main

       

}//class
