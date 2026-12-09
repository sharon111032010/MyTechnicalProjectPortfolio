package javanew;
public class t6_3{
    public static void main(String list[]){
        double lis[] []=new double [4] [3];
            lis[0] [0] = 0.0;
            lis[0] [1] = 0.1;
            lis[0] [2] = 0.2;
            lis[1] [0] = 1.0;
            lis[1] [1] = 1.1;
            lis[1] [2] = 1.2;
            lis[2] [0] = 2.0;
            lis[2] [1] = 2.1;
            lis[2] [2] = 2.2;
            lis[3] [0] = 3.0;
            lis[3] [1] = 3.1;
            lis[3] [2] = 3.2;
        for (int i = 0;i<lis.length;i++){
            for (int o = 0 ;o<lis[i].length;o++)
                System.out.print("lis["+i+"] ["+o+"]= "+lis[i] [o]+" ");
            System.out.println();
        }
        double A[][] ={{689,123,456},
                        {541,161,1.42,155,320,1.344},
                        {221.1018,21.11,21.241,2.24113},
                        {33152.0,321.1}};
        double max=A[0][0],
               maxI=0,
               maxO=0,
               min=A[0][0],
               minI=0,
               minO=0,
               sum=0;
               
        for (int i=0;i<A.length;i++){
            for(int o=0;o<A[i].length;o++){
                System.out.print("A["+i+"] ["+o+"]= "+A[i] [o]+" ");
                sum=sum+A[i][o];
                if (A[i][o]>max){
                    max=A[i][o];
                    maxI=i;
                    maxO=o;
                }
                if (A[i][o]<min){
                    min=A[i][o];
                    minI=i;
                    minO=o;
                }

            }
            System.out.println(); 
        }
        System.out.println("sum= "+sum+" A["+maxI+"] ["+maxO+"] ="+max+" A["+minI+"]["+minO+"] ="+min);
    }
}
