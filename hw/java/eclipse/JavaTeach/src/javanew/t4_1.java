package javanew;
/***************
  *成績等級級
  *8.15
  *@sharon
****************/
import java.io.*;
import java.lang.*;
public class t4_1
{
public static void main(String[] a) throws  IOException,NumberFormatException 
    {
        //BufferedReader br= new;
        
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in));
        int g;
        System.out.print("請輸入成績：");
        int num=Integer.parseInt(br.readLine());
        if (num<0||num>100) 
            System.out.println("輸入錯誤");
        else if (num>=90&&num<=100)
            System.out.println("等級為：A");
        else if (num>=80)
            System.out.println("等級為：B");
        else if (num>=70)
            System.out.println("等級為：C");
        else if (num>=60)
            System.out.println("等級為：D");
        else if (num>=0)
            System.out.println("等級為：E");
        System.out.print((num>=60&&num<=100)?"及格":(num>=0&&num<60)?"不及格":"");
        /********
        do{
            System.out.print("請輸入成績：");
            String g_1= br.readLine();
            g = Integer.parseInt(g_1);
        }while(g<0 || g>100);
        
        System.out.print("等級為：");

        if (g>=90 && g<=100)
            System.out.println("A");
            else if  (g>=80) 
                System.out.println("B");
            else if (g>=70) 
                System.out.println("C");
            else if (g>=60)
                System.out.println("D");
            else 
                System.out.println("E");

        System.out.println((g>=60 && g<=100)?"及格":"不及格");
        System.out.println((g>=90&&g<=100)?"A":(g>=80)?"B":(g>=70)?"c":(g>=60)?"D":"E");
        ********/
    }//main


}//class


