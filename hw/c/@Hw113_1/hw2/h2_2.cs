using System;

class Program
{
    static void Main()
    {
        int[] arr = { 12, 6, 26, 1, 58 };

        for (int i = 0; i < arr.Length - 1; i++)
        {
            for (int j = 0; j < arr.Length - i - 1; j++)
            {
                if (arr[j] > arr[j + 1])
                {

                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }
        foreach (int num in arr)
        {
            Console.Write(num + " ");
        }
    }
}

