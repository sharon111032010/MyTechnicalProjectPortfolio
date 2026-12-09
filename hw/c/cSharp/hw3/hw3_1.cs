// hw3_1.cs
namespace HW3
{
    public class Division
    {
        public static void hw3_1()
        {
            try
            {
                // 輸入整數 a
                Console.Write("輸入整數 a: ");
                int a = int.Parse(Console.ReadLine());

                // 輸入整數 b
                Console.Write("輸入整數 b: ");
                int b = int.Parse(Console.ReadLine());

                // 執行除法並顯示結果
                Console.WriteLine($"a/b = {a / b}");
            }
            catch (DivideByZeroException ex)
            {
                Console.WriteLine($"發生例外狀況: {ex.GetType()}，原因: 嘗試以零除");
            }
            catch (FormatException ex)
            {
                Console.WriteLine($"發生例外狀況: {ex.GetType()}，原因: 格式錯誤");
            }
            catch (OverflowException ex)
            {
                Console.WriteLine($"發生例外狀況: {ex.GetType()}，原因: 輸入的整數過大或過小");
            }
            finally
            {
                // 確保 finally 區塊內的敘述執行
                Console.WriteLine("finally 區塊內的敘述有執行到，且程式沒有異常中止。");
            }
        }
    }
}

