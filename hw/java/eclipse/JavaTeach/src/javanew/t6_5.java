package javanew;
import java.io.*;
public class t6_5{
    public static void main(String list[]){
        int A[]={111,222,333,444,555,666};
        printArray(A,"a");
        int B[][]={{111,222,333,444},
                   {555,666},
                   {777,888,999,}};
        printArrayTwo(B,"b");
        addArray(A,1000);
    }//main
    //陣列累加
    public static void addArray(int A[],int j){
        for(int i=0;i<A.length;i++){
            A[i]+=j;
        }
        printArray(A,"a");
    }//addArray
    //public static void addArray(int A[],int j){

    //輸出陣列
    public static void printArray(int A[],String name){
        for (int i =0;i<A.length;i++){
            System.out.print(name+"["+i+"]="+A[i]+"\t");
        }
        System.out.println();
    }//printArray
    //輸出二維陣列
    public static void printArrayTwo(int A[][],String name){
        for (int i=0;i<A.length;i++){
            for (int o=0;o<A[i].length;o++)
                System.out.print(name+"["+i+"] ["+o+"]= "+A[i][o]+"\t");
            System.out.println();
        }
    }//printArrayTwo
}//class
