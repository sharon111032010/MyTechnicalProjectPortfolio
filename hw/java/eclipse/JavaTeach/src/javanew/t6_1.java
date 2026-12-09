package javanew;
public class t6_1{
    public static void main(String list[]){
        int n1=1,
            n2=2,
            n3=3,
            n4=4,
            n5=5;
        System.out.println("n1= "+n1);
        System.out.println("n2= "+n2);
        System.out.println("n3= "+n3);
        System.out.println("n4= "+n4);
        System.out.println("n5= "+n5);

        int lis[]=new int[5];
        lis[0]=0;
        lis[1]=1;
        lis[2]=2;
        lis[3]=3;
        lis[4]=4;
        System.out.println("lis[0]="+lis[0]);
        System.out.println("lis[1]="+lis[1]);
        System.out.println("lis[2]="+lis[2]);
        System.out.println("lis[3]="+lis[3]);
        System.out.println("lis[4]="+lis[4]);

        for(int i=1;i<lis.length;i+=1)
            System.out.println("lis["+i+"]= "+lis[i]);
        System.out.print("[");
        for(int i=1;i<lis.length-1;i+=1)
            System.out.print(lis[i]+",");
        System.out.println(lis[lis.length-1]+"]");

        
        
    
    }
}
