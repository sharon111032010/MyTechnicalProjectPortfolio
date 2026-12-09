//這是陣列練習
//最外面的 資料夾
package Test1214;
// 公開的類別
public class t6Arr02
{
    //主方法
    public static void main (String arr[]){
        int [] ages= new int[5];//宣告陣列 並給5個空間
        ages[0]=5;//第一個空間為數字五
        for(int i = 1;i<ages.length;i++){//for 回圈重複 使 arr 的值為 i 
                                         // ages.length 是 ages 的長度
            ages[i]=i;// 予值
        }
        for(int i = 0;i<ages.length;i++){// for 回圈重複印出 arr的值
            System.out.println("arr第"+(i+1)+"個值為:"+ages[i]);//列印 arr值
        }

    }
}
