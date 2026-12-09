using System;

class Program
{
    static void Main()
    {
        Console.Write("year:");
        int year = int.Parse(Console.ReadLine());

        if ((year % 400 == 0) || (year % 4 == 0 && year % 100 != 0))
        {
            Console.WriteLine("Y");
        }
        else
        {
            Console.WriteLine("N");
        }
    }
}
