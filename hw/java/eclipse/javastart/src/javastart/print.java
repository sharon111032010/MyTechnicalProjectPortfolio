package javastart;
class print{
    //列印一維陣列(int型態
    void arrayOne(int A[],String a){
        System.out.print(a+"=[");
        for(int i=0;i<A.length-1;i++)
            System.out.print(A[i]+", ");
        System.out.println(A[A.length-1]+" ]");
    }//printArray

    //列印一維陣列(double型態   
    void arrayOne(double A[],String a){
        System.out.print(a+"=[");
        for(int i=0;i<A.length-1;i++)
            System.out.print(A[i]+", ");
        System.out.println(A[A.length-1]+" ]");
    }//printArray

    //列印二維陣列(int型態   
    void arrayTwo(int A[][],String a){
        for(int i=0;i<A.length;i++){
            for (int o=0;o<A[i].length;o++)
                System.out.print(a+"["+i+"]["+o+"]:"+A[i][o]+"\t");
            System.out.println();
        } 
    }//printArrayTwo

    //列印二維陣列(double型態   
    void arrayTwo(double A[][],String a){
        for(int i=0;i<A.length;i++){
            for (int o=0;o<A[i].length;o++)
                System.out.print(a+"["+i+"]["+o+"]:"+A[i][o]+"\t");
            System.out.println();
        } 
    }//printArrayTwo

}//class
