/**
 * 1. 建立一個 Product 類別，包含 name、price 和 quantity 屬性。
   創建一個 ShoppingCart 類別，具有 items 屬性，用來存放購物車中的商品。
   實現一個 totalPrice 方法，使用箭頭函數計算購物車中所有商品的總價。*/
   class Product {
    name: string="";
    price :number =0;
    quantity : number=0;
    constructor(name:string,price :number,quantity:number){
      this.name=name;
      this.price=price;
      this.quantity=quantity;
  }}
  class ShoppingCart{
    itme:Product[]=[];
    addItem(produce:Product):void{
      this.itme.push(produce);
    }
    totalPrice=():number=> this.itme.reduce((total,item)=>total+item.price*item.quantity,0)
  }
  const p1=new Product("praduct1",10,3);
  const p2=new Product("produce",20,5);
  const shoppingCart1=new ShoppingCart();
  shoppingCart1.addItem(p1);
  shoppingCart1.addItem(p2);
  const total1 =shoppingCart1.totalPrice();
  console.log("購物車總價格:"+total1);
  
  /**
  2. 創建一個 Color Enum，包含基本顏色如 Red、Green、Blue。
      實現一個函數 extendColor，使用箭頭函數將 Color Enum 擴充，加入額外的顏色如 Yellow、Purple。
   */
  
  // 定義原始的 Color Enum
  enum Color {
    Red = "Red",
    Green = "Green",
    Blue = "Blue",
  }
  const extendColor = (o: typeof Color, newColor: string): typeof Color => {
  
    const extendedColor = { ...o, [newColor]: newColor } ;
  
    return extendedColor;
  };
  const c1 = Color;
  
  const c2 = extendColor(c1, "Yellow");
  const c3 = extendColor(c2, "Purple");
  
  console.log("原始 :", Object.values(c1));
  console.log("加上yellow", Object.values(c2));
  console.log("加上yellow,purple", Object.values(c3));

/**
 * https://www.typescriptlang.org/zh/play?#code/PQKhCgAIUhGA6SgvvUNNegAOUNAKkAKAnA9gCYCuAxgC6SB6GYKRKgMP+CgyoNQqkAdgIYC2ApoIAMADrgCWpbpEAxKpACOxdq3JDyAT0iAbHUDkBoCAGKJEiBXJSSZIAZQAW+fvyGsA5gGF2uSrTqB3RUCQ5pEXdOAZzXqdIAUroBh8oAa2oB8poA-MYCWToBTcYC0coAhboBiqoCDKtq6kIBn2oB-zkbk+OTsADZ4ImKAnaaAqzZ0gP7yQYC13oC0GYC-ioAepoAQUYDp3rGJgAJG7ulJgLx+gJ8KmiDA4KQl7L7+eERklADeOhw8AFyQvuTCtgC8AETHANw6ghWQW6zEnABG3LiQhwAMF7oycgrKN2z3J64d6fSCkfCsPa4Fb4XAACk23C2UOsNgANFdRDc7o9nmjvvJFEpboDngBKdZZSDkUxCXzwRGHRGg3Q0unwTHcQ6clnU2n0gm-JSHQVEi4AX3FMzmCxM5ksqIcTkpXnI2yWJAoAG0ALqHXWg9iEQgASXIPjhgmWoi2GpWZK2ADd8EJCCrWfz4IoeBziL5TJaCJruGTQVLWUVSuVRIc4Q6cUDDgA+Pns73ceC4bjBuFwwrFEpo7ycMnJ-OlADUxY5wlEIGrouUaLeZPAUvBkMo-FgTO4AHccEGVnDjoIjStYMc0bA3miAMyhmYQvaQfgAJl7A7tFBHVuDU7Xs4ArIuOyv-RYrLYleQe6x+3LL4rHOQ4xcLwrry+EEbTebOJasCLh+V72N+8C-maFrrqey6UOWJSwK8IHPk4CAIdG3BvkukL4CUGYlPgNgjn04yADwWWzHBWCFARc4CgBAa6IAYRh2HhsKQAAojijBMIAX+qADTmgDyGYATkGAEGakAAErZrwADiWbcKwvAAEIlMQ3CZFkeSYB0kDcAAHuarCEGxhG4PUTRtO0gDgOpApkcdx9yQIALyaAKKKdCAAVKgCmioAshmAGiaSSiRJACa3AlIRfa8NgxC4Pw+GZFM4D0cAkCAFnagCV-oA+cqANOaSR2exLyOZw4CKU59kvCq0mEK8kDHFVU46PJ3CKTVxxNYpDW6Kp6mtd13ANe2cF6YZikmQVNVwvgOzKPw3D4AAZvlZlomw-blTsKK2A61JKLNC1LRxyaQOsOhnpQBlGYQ2blTVqyQPAD34CtWr3n25U6jsr03eKkB0boWbkDFrDDZd10FRKFxnWCSGHAduB0VDpBrjVF2jeVcKkLAK3HKF4X4H2xywZ2YJzijI3GejSPY9FsX4YTCPLnhBFESOOU3FOkAAPIPAAVtwFDwI6pTqb4GNAUTvhM-AhHEccHmAFByShhRFHPc3zAtC2p3Ci0jZIS1LMsjgrSt432GIxXF-UrWr-PkILwvaxjC6LkAA

 */