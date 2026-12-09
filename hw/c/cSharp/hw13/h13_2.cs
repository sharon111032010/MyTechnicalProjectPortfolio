using System;

class Shape
{
    public double Area { get; protected set; } // 面積屬性

    public virtual void ComputeArea()
    {
        Area = 0;
        Console.WriteLine("Area is not defined for Shape.");
    }
}

class Rectangle : Shape
{
    public double Length { get; set; } // 長度屬性
    public double Width { get; set; }  // 寬度屬性

    public override void ComputeArea()
    {
        Area = Length * Width;
        Console.WriteLine($"Rectangle Area: {Area}");
    }
}

class Cube : Rectangle
{
    public double Height { get; set; } // 高度屬性

    // 計算體積的方法
    public void ComputeVolume()
    {
        double volume = Length * Width * Height;
        Console.WriteLine($"Cube Volume: {volume}");
    }
}

class Program
{
    static void Main(string[] args)
    {
        // 建立 Cube 物件
        Cube cube = new Cube();

        // 輸入長、寬和高
        Console.Write("Enter length of the cube: ");
        cube.Length = Convert.ToDouble(Console.ReadLine());

        Console.Write("Enter width of the cube: ");
        cube.Width = Convert.ToDouble(Console.ReadLine());

        Console.Write("Enter height of the cube: ");
        cube.Height = Convert.ToDouble(Console.ReadLine());

        // 計算並顯示面積
        cube.ComputeArea();

        // 計算並顯示體積
        cube.ComputeVolume();
    }
}

