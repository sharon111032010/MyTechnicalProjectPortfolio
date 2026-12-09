// See https://aka.ms/new-console-template for more information

// Program.cs
using System;
using HW3;  // 導入 hw3_1.cs 中的命名空間

class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine("hw3_1");
        Division.hw3_1();  // 呼叫 hw3_1.cs 中的靜態方法
        Console.WriteLine("hw3_2");
        Hw3_2.hw3_2();
        Console.WriteLine("hw3_3");
        Hw3_3.hw3_3();

        
    }
}

