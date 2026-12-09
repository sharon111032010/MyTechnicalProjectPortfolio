package javanew;
/***************
  *8.17.2022
  *反回回圈
  *此程式為 利用while做回圈後退（最好的方法是switch!!!
  *利用time_1,2,3做次數的回傳（和switch類似 有些地方有if判斷試否跳過！
  *＠sharon
**************/

import java.io.*;
public class t5_5{ 
    public static void main(String lis[])throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int a,b,number,time_2=0,time_4=0,time_3=0;
        a=((int)(Math.random()*10+1));//ans為答案
        b=((int)(Math.random()*10+1));//ans為答案
        System.out.print(a+"+"+b+"= ? 求值為：");
        number =Integer.parseInt(br.readLine()) ;//number是輸入數字
        while(time_4!=3 ){//還沒處理條件
            while((a+b)!=number){
                if(time_2>=3)
                    break;
                if(time_3>=3)
                    break;
                a=((int)(Math.random()*10+1));//ans為答案
                b=((int)(Math.random()*10+1));//ans為答案
                System.out.print(a+"+"+b+"= ? 求值為：");
                number =Integer.parseInt(br.readLine()) ;//number是輸入數              
            }// + while

            time_2=0;//ok
            int time_1=0;//ok

            while((a-b)!=number){
                if (time_1>=3)
                    break;
                if(time_2>=3)
                    break; 
                if(time_3>=3)
                    break;
                a=((int)(Math.random()*10+1));//ans為答案
                b=((int)(Math.random()*10+1));//ans為答案
                System.out.print(a+"-"+b+"= ? 求值為：");
                number =Integer.parseInt(br.readLine()) ;//number是輸入數字
                time_1+=1;
            }// - 的while

            time_3=0;     
            time_2=0;

            while((a*b)!=number){
                if (time_1>=3)
                    break;
                if(time_2>=3)
                    break;
                if(time_3>=3)
                    break;
                a=((int)(Math.random()*10+1));//ans為答案
                b=((int)(Math.random()*10+1));//ans為答案
                System.out.print(a+"*"+b+"= ? 求值為：");
                number =Integer.parseInt(br.readLine()) ;//number是輸入數字
                time_2+=1;
            }// * 的while
            
            while((a/b)!=number){
                if (time_1>=3)
                    break;
                if(time_2>=3)
                    break;
                if(time_3>=3)
                    break;
                a=((int)(Math.random()*10+1));//ans為答案
                b=((int)(Math.random()*10+1));//ans為答案
                System.out.print(a+"/"+b+"= ? 求值為：");
                number =Integer.parseInt(br.readLine()) ;//number是輸入數字                
                time_3+=1;
                if((a/b)==number)
                    time_4=3;
            }// "/" 的while
        }//while
    }//main
}//class
