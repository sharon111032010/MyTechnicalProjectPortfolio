using System;

namespace HW3
{
    public class Hw3_2
    {
        public static void hw3_2()
        {
            try
            {
                // 輸入陣列元素個數
                Console.Write("輸入整數陣列變數 ary 的元素個數(num): ");
                int num = int.Parse(Console.ReadLine());
                int[] ary = new int[num];

                // 輸入並顯示第 n 個元素
                Console.Write("輸入整數 n (然後輸出陣列變數 ary 的第 n 個元素): ");
                int n = int.Parse(Console.ReadLine());
                Console.WriteLine($"整數陣列 ary 的第 {n} 個元素為: {ary[n]}");

                // 輸入字串
                Console.Write("輸入一段文字存入字串變數 str: ");
                string str = Console.ReadLine();

                // 輸入並顯示字串變數 str 的第 m 個字元
                Console.Write("輸入整數 m (然後輸出字串變數 str 的第 m 個字元): ");
                int m = int.Parse(Console.ReadLine());
                Console.WriteLine($"字串變數 str 的第 {m} 個字元為: {str[m - 1]}");
            }
            catch (IndexOutOfRangeException ex)
            {
                Console.WriteLine($"發生例外狀況: {ex.GetType()}，原因: 索引在陣列的界限之外");
            }
            catch (ArgumentOutOfRangeException ex)
            {
                Console.WriteLine($"發生例外狀況: {ex.GetType()}，原因: 字串索引超過範圍");
            }
            finally
            {
                Console.WriteLine("finally 區塊內的敘述有執行到，且程式沒有異常中止。");
            }
        }
    }
}

