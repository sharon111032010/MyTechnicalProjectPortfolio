/****************
  *資料庫範圍
  *8/12/2022
  *@sharon
  *溢位處理
  ＊通常小數是double!!!!!!!!!!!!!!!!!!!!!!!!!!
*****************/
package javanew;
import java.lang.*;
public class t1_1
{
    public static void main(String lis[])
    {
        int imax=java.lang.Integer.MAX_VALUE;//玩整的宣告（？
        int imin=Integer.MIN_VALUE;//非正式呼叫
        System.out.println("int最大值="+imax+" int最小值="+imin);
        System.out.println(Integer.max(imax,imin));
        System.out.println("overflow;"+(long)imax+1+" "+(long)imin+1);
//自動轉換： 相加時 相容性 轉換成大型態
//強制轉換：player 做的
      
    }
}

