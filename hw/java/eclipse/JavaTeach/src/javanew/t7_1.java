package javanew;
public class t7_1{
    public static void main(String list[]){
        people sharon = new people();
        System.out.print(sharon.eye);
        sharon.eat();
        System.out.println();
        new star().starO(5);
        int A[]={15,67,8,7,2,4,6,99};
        //new print().
        new print().printArray(A,"a");// 不知道哪裡錯了？
    }
}
class star{

    void starO (int o){
        for(int i=0;i<o;i++)
            System.out.print("*");
        System.out.println();
    }
}

