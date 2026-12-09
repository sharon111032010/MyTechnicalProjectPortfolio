using System;

namespace HW3
{
    public class Hw3_3
    {
        public static void hw3_3()
        {
            try
            {
                // 輸入兩個整數
                Console.Write("輸入整數 a 及 b (以空白隔開): ");
                string[] input = Console.ReadLine().Split();
                int a = int.Parse(input[0]);
                int b = int.Parse(input[1]);

                // 檢查除以零的情況並拋出例外
                if (b == 0)
                {
                    throw new DivideByZeroException("b=0，無法計算 a/b");
                }

                // 計算結果
                Console.WriteLine($"a/b = {a / b}");
            }
            catch (DivideByZeroException ex)
            {
                Console.WriteLine($"例外狀況原因: {ex.Message}");
                Console.WriteLine($"例外狀況類型: {ex.GetType()}");
            }
            finally
            {
                Console.WriteLine("finally 區塊內的敘述有執行到，且程式沒有異常中止。");
            }
        }
    }
}

