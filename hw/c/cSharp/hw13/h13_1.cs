using System;

class Shape
{
    public double Area { get; protected set; } // 面積屬性

    // 計算面積的方法（虛擬方法，供子類別覆寫）
    public virtual void ComputeArea()
    {
        Area = 0;
        Console.WriteLine("Area is not defined for Shape.");
    }
}

class Rectangle : Shape
{
    public double Length { get; set; } // 長方形長度屬性
    public double Width { get; set; }  // 長方形寬度屬性

    // 覆寫 ComputeArea 方法以計算長方形面積
    public override void ComputeArea()
    {
        Area = Length * Width;
        Console.WriteLine($"Rectangle Area: {Area}");
    }
}

class Program
{
    static void Main(string[] args)
    {
        // 建立 Rectangle 物件
        Rectangle rect = new Rectangle();

        // 輸入長和寬
        Console.Write("Enter length of the rectangle: ");
        rect.Length = Convert.ToDouble(Console.ReadLine());

        Console.Write("Enter width of the rectangle: ");
        rect.Width = Convert.ToDouble(Console.ReadLine());

        // 計算並顯示面積
        rect.ComputeArea();
    }
}

