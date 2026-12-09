/*
 *if else 選擇性結構
 *判斷雙偶
 *12.7
 * */
//package java1130;
import java.util.*;
public class t5{
    public static void main(String arr[]) throws java.io.IOException {
        //定義 掃瞄器
        //有點像緩衝區讀取器的用法
        Scanner keyin = new Scanner(System.in);
        
        System.out.print("input a number ");//tipe user input
        int num = keyin.nextInt();// save user input 
        
        System.out.print("the number is "+ num);
        
        if (num%2==0) 
            System.out.print("the number is even\n");
        else
            System.out.print("the number is odd\n");

    }
}
