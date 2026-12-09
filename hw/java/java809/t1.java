//package java809;
/*****************
  *8/12.2022
  *@sharon 
  *基本資了型態
  *執行檔案和編譯時要到java809底下輸入：javac t1.java ; java java809.t1
****************/
public class t1
{
    public static void main(String list[])
    {
        int a=8;
        System.out.println("a="+a);
        System.out.println("++a = "+(++a));
        System.out.println("a="+a);
        System.out.println("a-- = "+(a--));
        System.out.println("a="+a);
        System.out.println("-------------------");
        char c1='a',c2=97,c3='\"';
        System.out.println("c1="+c1+", c2="+c2+", c3="+c3);
        int i1='a',i2=97,i3=(int)97.5;
        System.out.println("i1="+i1+", i2="+i2+", i3="+i3);
        float f1=97,f2='a',f3=97.5f;
        System.out.println("f1="+f1+", f2="+f2+", f3="+f3);
        boolean b1=true,b2=false;
        System.out.println("b1="+b1+", b2="+b2);
        
    }
}
