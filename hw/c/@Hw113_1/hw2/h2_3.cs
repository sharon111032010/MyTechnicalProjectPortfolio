using System;
class Program{
    static void Main(){
        int[] data = { 5, 7, 12, 16, 26, 58, 71 };
        Console.Write("find  num: ");
        int target = Convert.ToInt32(Console.ReadLine());
        int left = 0;
        int right = data.Length - 1;
        bool found = false
        while (left <= right){
            int mid = (left + right) / 2;

            if (data[mid] == target){
                Console.WriteLine($"{target}index is {mid}");
                found = true;
                break;
            }
            else if (data[mid] < target){
                left = mid + 1;
                
            }
            else{
                right = mid - 1;}
        }
        if (!found){
            Console.WriteLine("can't find");
        }
    }
}

