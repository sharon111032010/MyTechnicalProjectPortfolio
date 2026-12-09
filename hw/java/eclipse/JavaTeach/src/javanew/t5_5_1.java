package javanew;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

/*******************
 *數字題目
 *8.28
 *@sharon
 *有階層  4個關卡 若連續答錯3次 會降一個階層 用switch寫的
 ******************/
public class t5_5_1{ 
    public static void main(String lis[])throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int a,b,number,time=1,count=3;
        while(time!=5){
            a=((int)(Math.random()*10+1));//ans為答案
            b=((int)(Math.random()*10+1));//ans為答案
            System.out.print(time+" ");
            
            switch (time){
                case 1:
                    System.out.print(count+" ");
                    System.out.print(a+"+"+b+"= ? 求值為：");
                    number =Integer.parseInt(br.readLine());//number是輸入數字
                    if (number==(a+b))
                        time+=1;
                    break;
                case 2:
                    System.out.print(count+" ");
                    System.out.print(a+"-"+b+"= ? 求值為：");
                    number =Integer.parseInt(br.readLine());//number是輸入數字
                    if (number==(a-b)){
                        time+=1;
                        count=3;
                    }    
                    else{
                        count-=1;
                        if(count==0){
                            time-=1;
                            count=3;
                        }
                    }
                    break;
                case 3:
                    System.out.print(count+" ");
                    System.out.print(a+"*"+b+"= ? 求值為：");
                    number =Integer.parseInt(br.readLine());//number是輸入數字
                    if (number==(a*b)){
                        time+=1;
                        count=3;
                    }
                    else{
                        count-=1;
                        if(count==0){
                            time-=1;
                            count=3;
                        }
                    }
                    break;
                case 4:
                    System.out.print(count+" ");
                    System.out.print(a+"/"+b+"= ? 求值為：");
                    number =Integer.parseInt(br.readLine());//number是輸入數字
                    if (number==(a/b)){
                        time+=1;
                        count=3;
                    }
                    else{
                        count-=1;
                        if(count==0){
                            time-=1;
                            count=3;
                        }
                    }
                    break;
            }//swich
        }//while
    }//main
}//class
