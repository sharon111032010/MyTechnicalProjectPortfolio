using System;
class Program
{
    static void Main()
    {

        Console.Write("input number:");
        double allowance = Convert.ToDouble(Console.ReadLine());


        double totalExpense = 0;

        for (int i = 1; i <= 7; i++)
        {
            Console.Write($"{i}: ");
            double dailyExpense = Convert.ToDouble(Console.ReadLine());
            totalExpense += dailyExpense;
        }

        Console.WriteLine(totalExpense);
        if (allowance - totalExpense >= 0)
        {
            Console.WriteLine( allowance - totalExpense);
        }
    }
}

