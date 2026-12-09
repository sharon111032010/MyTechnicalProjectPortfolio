using System;
class Program
{
    static void Main()
    {
        const string correctPassword = "0000";
        int attempts = 0;
        while (attempts < 3)
        {
            Console.Write("passowrd:");
            string password = Console.ReadLine();
            if (password == correctPassword){
                Console.WriteLine("right");
                break;
            }
            else{
                Console.WriteLine("error");
                attempts++;
            }
            if (attempts == 3)
            {
                Console.WriteLine("overlond");
            }
        }
    }
}

