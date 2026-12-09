using System;
using System.Linq;

class Program
{
    static void Main()
    {
        Random rand = new Random();
        int[] lottoNumbers = new int[6];
        int count = 0;

        while (count < 6)
        {
            int newNumber = rand.Next(1, 50); 
            if (!lottoNumbers.Contains(newNumber))
            {
                lottoNumbers[count] = newNumber;
                count++;
            }
        }

        Array.Sort(lottoNumbers); 
        Console.WriteLine("number is : " + string.Join(", ", lottoNumbers));
    }
}

