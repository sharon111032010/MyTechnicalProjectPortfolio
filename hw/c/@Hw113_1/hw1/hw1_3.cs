using System;

class Program
{
    static void Main()
    {
        Console.Write("num:");
        int number = int.Parse(Console.ReadLine());
        int reversed = 0;

        while (number > 0)
        {
            int digit = number % 10;
            reversed = reversed * 10 + digit;
            number /= 10;
        }

        Console.WriteLine(reversed);
    }
}

