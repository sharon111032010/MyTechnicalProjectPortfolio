package javastart;

import java.io.*;
public class t6_4_1{
    public static void main(String list[]) throws IOException{
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        System.out.print("請輸入商品個數:");
        int A_1 = Integer.parseInt(br.readLine());
        int A[]=new int [A_1]; 
        for(int i=0;i<A_1;i++){
            System.out.print("請輸入"+(1+i)+"商品價格:");
            A[i] = Integer.parseInt(br.readLine());
        }
        System.out.print("請輸入員工數:");        
        int B_1 = Integer.parseInt(br.readLine());
        int B[][]=new int [B_1][A_1];
        for (int i=0;i<B.length;i++){
            for(int o =0;o<B[i].length;o++){
                System.out.print("請輸入"+(1+i)+"員工"+(o+1)+"商品數量:");
                B[i][o] = Integer.parseInt(br.readLine());
            }
        }
        int a=0,max=0,work=0,sum=0;
        for(int i=0;i<B.length;i++){
            for(int o=0;o<A.length;o++){
                a+=A[o]*B[i][o];
            }
            sum=a;
            a=0;
            System.out.println("worker "+(i+1)+"營業額："+sum+"元 "+"達成比率"+(sum/100.0)+"%");
            
            if (sum>max){
                sum+=max;
                work=i;
            }
        }
        System.out.println("最高為：worker "+(work+1)+" "+sum+" 元");
    }
}

