//找出最大值和最小值
//三元運算值和判斷式的使用
//判斷巢狀式
//package java1130;
public class t3{
    public static void main(String arr[]){
        int x=5,y=10,z=8,max,min;
        //比大 三元運算質的使用
        max = x>y ? x : y ;
        max = max>z ? max : z;
        System.out.println("最大值"+max);
        System.out.println("三元運算質，判斷最大數");
        System.out.printf("%d,%d,%d 最大數值為：%d\n",x,y,z,max);
        //比小 判斷是
        if (x<y)
            min=x;
        else 
            min=y;
        //分兩塊寫
        if (min<z)
            min=min;
        else 
            min=x;
        System.out.println("判斷式，判斷最小數");
        System.out.printf("%d,%d,%d 最小數值為：%d\n",x,y,z,min);
        //比大 另一種 判斷是寫法 巢狀
        if (x>y){
            if(x>z)
                max=x;
            else
                max=z;
        }else{
            if (y>z)
                max=y;
            else 
                max=z;
        }//else
        System.out.println("巢狀判斷式，判斷最大數");
        System.out.printf("%d,%d,%d 最大數值為：%d\n",x,y,z,max);
    }//main
}//class
