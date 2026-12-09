package javanew;
/***************
 *終極密碼
 *8.28
 *@sharon
 *有一個小問題：如果1~100輸入200  提示字會變成1~200
 ***************/
import java.io.*;
public class t6_1_1{
    public static void main(String list[])throws IOException{
        BufferedReader br =new BufferedReader (new InputStreamReader(System.in));
        int ans=(int)(Math.random()*100+1),number,j=0,k=100;
        System.out.print(ans);
        do{
        System.out.print("請輸入"+j+"~"+k+"的數:");
        number = Integer.parseInt(br.readLine());
        if (ans<number){
            k=number;
        }
        else if (ans>number){
            j=number;
        }
        }while(number!=ans);


        
    }
}

