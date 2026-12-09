package javanew;
//package javanew;
class add{
    
}
public class t12_1{
    public static void main(String list[]){
        int A[]=new int [5];
        try{
            A[10]=999;
        }catch(Exception e){
            A[A.length-1]=999;
            System.out.println("1.[Catch]例外發生，改存到Ａ["+(A.length-1)+"]="+A[(A.length-1)]+" 錯誤訊息為"+e);
        }
        finally{
            System.out.println("執行");
        }
        System.out.println("end A[0]"+A[0]);
    }
}

