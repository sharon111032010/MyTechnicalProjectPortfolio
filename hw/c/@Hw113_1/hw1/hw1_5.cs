using System;

class Program
{
    static void Main()
    {
        Console.Write("input str1:");
        string str1 = Console.ReadLine();

        Console.Write("input str2:");
        string str2 = Console.ReadLine();

        int firstIndex = str2.IndexOf(str1);
        int lastIndex = str2.LastIndexOf(str1);

        Console.WriteLine(firstIndex);
        Console.WriteLine(lastIndex);
    }
}

