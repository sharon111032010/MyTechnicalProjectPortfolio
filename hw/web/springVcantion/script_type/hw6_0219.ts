/**
 * 1.題目：商品管理系統
創建一個 Product的Interface，包含 id、name、price 屬性。
創建一個 ProductManager 類別，具有 products 屬性（Product 陣列）。
實現一個 getProductById 方法，使用箭頭函數，通過給定的 id 返回相應的商品。*/
interface Product {
  id:number;
  name : string ;
  price: number;
};
class ProductManager {
  products: Product[]=[
    {
      id: 0,
      name: "n1",
      price: 10
    },{
      id: 1,
      name: "n2",
      price: 20
    },{
      id: 2,
      name: "n3",
      price: 30
    },
  ];
  getProductById = (num:number):Product|undefined =>{
    return this.products.find(product => product.id === num);
  }
}
const Q6_1 =new ProductManager();
console.log(Q6_1.getProductById(0));

/**
 * 2. 題目 :
創建一個 Calculator 類別，具有 numbers 屬性（數字陣列）。
實現一個 performOperation 方法，使用 forEach 函數，通過給定的運算符執行相應的數學操作。
實現一個 filterNumbers 方法，過濾陣列中的奇數。
**/
class Calculator {
  num: number[] = [5,6,7,8,9];

  performOperation = (sign: string): number  => {
    let result: number;
    
    switch (sign) {
      case "+":
        result = 0;
        this.num.forEach((num) => {
          result += num;
        });
        break;
      case "-":
        result = this.num[0];
        this.num.slice(1).forEach((num) => {
          result -= num;
        });
        break;
      case "*":
        result = 1;
        this.num.forEach((num) => {
          result *= num;
        });
        break;
      case "/":
        result = this.num[0];
        this.num.slice(1).forEach((num) => {
          result /= num;
        });
        break;
      default:
        console.error("Invalid operator");
        return 0;
    }
    return result;
  }
  filterNumbers=():number[]=>{
    return this.num.filter(num => num % 2 !== 1);
  }
}
const Q6_2 =new Calculator;
console.log(Q6_2.performOperation("+"));
console.log(Q6_2.filterNumbers());
/*
  3. 題目 : 
創建一個 Employee的Interface，包含 id、name、role 屬性。
創建一個 EmployeeDatabase 類別，具有 employees 屬性（Employee 陣列）。
實現一個 getEmployeesByRole 方法，返回指定角色的員工。*/
interface Employee{
  id :number;
  name :string;
  role:string;
}

class EmployeeDatabase {
  employess:Employee[]=[{
    id: 0,
  name: "s1",
  role: "boss"
  },{
    id: 1,
  name: "s2",
  role: "employess"
  },{
    id: 2,
  name: "s3",
  role: "manager"
  },
  ];

  getEmployeesByRole = (s:string):Employee|undefined =>{
    return this.employess.find(e => e.role ==s);
  } 
}
const Q6_3= new EmployeeDatabase();
console.log(Q6_3.getEmployeesByRole("boss"));

/*
4 題目 :
創建一個 Student的Interface，包含 id、name、grades 屬性。
創建一個 Gradebook 類別，管理學生與成績的對應關係。
實現一個 calculateAverageGrade 方法，計算學生的平均成績。
 */
interface Student {
  id :number ;
  name :string;
  grades:number;
}
class Gradebook{
  students:Student[]=[{
    id: 0,
    name: "s1",
    grades: 50
  },{
    id: 1,
    name: "s2",
    grades: 70
  },{
    id: 2,
    name: "s3",
    grades: 80
  },
  ];
  calculateAverageGrade=():number=>{
    const totalGrade = this.students.reduce((acc, student) => acc + student.grades, 0);
    return totalGrade / this.students.length;
  }
}
const Q6_4=new Gradebook ();
console.log(Q6_4.calculateAverageGrade());





/**
 * 只可以使用filter或map，自行評估要怎麼用這兩個函數來處理相應問題
 */

/**
 * 陣列處理方式如果要跑回圈只能使用foreach
 */


/*
 https://www.typescriptlang.org/zh/play?#code/PQKhCgAIUhGA6QMhmDu3QWP+DFVQgyqELvQYC6G+fQR19xBXJUC+9QADlBoBUgAUAnAewBMBXAYwBdAQtwEkA7TgFN6AMwCG7IYBh-wKDKgahVIAS2aBABn7iAtkNUAHekqmRANjqByA0BADKUo0GLDpwCy4jQHMRkQHoZgUiVpgd0VAkOaQ+nZcAM4mpoAQ-7ZsXJCAxmmA6EqAkP+WgGfagH-O1JBunDH2AEIAnrzMkICdpoCrNtKA-vKAFK6Atd6AtBmAv4qAHqbSgFgJgHIJgGa+gFna3MplgCvxgHtqgB9ugJOG3FjmIMDgSoIiEkb5cQDeUMMAXPysmgBGIgDcOxrakLuQoZwG-C6Q55BBBlI3B8dn4AC+5+wADbiULhDaOZziNz0SDbV7BWKcUI3cEAbQAugBeVE7V5w14ElQ3AAMABpcQTLkIbgAifiwGnkgkE-SGalwYkU36k-HMolwJnMyBU2n8ABMjIp8Pe7LFnOZ3N5hOYNzFguZIsgdIAzJKhW82TdtfKCdyduiXjkhHkmIjiqVIJjIAAKL77Q4negASl24IAPqx+MwhKJlkIypiAHxK+jW1j0fiQTgACyUoXgCPs6dDQedmbiUbeIU48BUjsxTq+Xstvz+4HYjH4d0gAEUAGwAfVgjv4QgA7nRbfYnK4RM7q-XG6FGIChPBAYwXM72134LlwfbmM7iV6J+BQBBoJAxfBIChrlZsgBhcSA9isYGcRgw7x+QJfT3hMyRNqAdW0kqk4CZNkuirM+mgAPKgfQ4icEojYVNU9SQKIz4AKKSMmkDtF0fSDIA0gmAOnegBk3oA7+qADIR0zcG0gAe2oAsyaADry6RZDQoaAsI9AAHIeiI4RVNI3SAH-2SSALRy3CAOKabSWGAixAiC4Q3neD6wc+sIXIcnw8fQGKOpAqIAKykm2pIAOykgAHKSACcFrgDs0GofQkHQbB8GJk6zqhEoLj8DcdwPC4PrClpryFkqs6cJAsahA+nCad89CWq8FKhH2SicOwWGed5-Bemp+rsCCQhagA1DSuxSgS0WxbpxJJUKKZpvAXzwI5GGZc6rqHHlYWVcy1XsZAJWVoc9UKhO+qvEcsbiAA1mNkCFaExU0gAtOVfVRUIMWDU6jXpl8qLErZk1JqmB2HPAoSAmyzqwF6rXoZhnVVo6kb5adW07ZFq0jZoC2vL8E2TdNQhzQtS0rSAG2nQNkVOrAANnU1LVtc9XWaD171KvqcPQH9SNA0joPg5VkNasAMOTXje3nc1hxHSdk37fTmhXTdUh3Q9aMdRjWMfbD201cABObUTm0k-NlXBhIsUVadDZNjOc4iEw9DOjSAgAG63mWjAuU+9A0sDuNxgmkB1VyFKxpw8aJnDNY7GxHHcQloSYuO7oJRiUYxmbiYs6jSjsWOXxvcFmiQAApMekAAIQVnAwO1rWivNiuYo9v2kCKfej7PgCU7K-Oi7Lp2J4OeBUEiK5jYa2Vu6F0rs4l0uGetcHLtaaE44TqAOzaqe543JeNBoZougLkUQhCHwKxiJIMgKMM6haDoTCzhEljkNk4+T4w09CAAIrB4hHEVng+AEkBCBPU8z1+UR7-fxUAcx2S5M-B8P8UABKyuIWkOMQA4Mb9EAEuRgAnIO4IAQ5VACnuvMRYywOJrGKl-Q++Iyxe09JaKk1x-LLBcJaDe1J8GPHOLWeswJQSQDQTPE+nAz4X3xLffe09QS7FoUIH2qIlT8jJBcNetJQgMkFMQ2kRxGCghpDsRUFJ+SwEFJqGkoQJSiOVrSFh98pEyJ5HIlUx5FGCK1KEXUajZy0k0JCaE0jAaClsjsT+d9v7bT-gAjyyJSGBQ4U4w+AYgwhjDBGaM1t-bI3TJo7+oIO65mKoWOcxDyyhGTpAOsadIorm1JWbOnD6GMOWuOJu04W4Ljbp2QejjWE-yKP-WcGsJFSMbnZfuAAWM8yALw7xoAAZVtsGQQc9kGLzkIoFQq9tCqBcDBYMj9t7WEgAAcSmUICRjBZqX2kHgGigB8V0AOBBgAEI0AHx+3BACwOlMQAO6mACH5d+NBCpKUfEIAAglrGubhFniGDIAwAEFGEW2dwQAznqAHF1Q5lhoCIPnigyAPTWB9MihgsoWD3A4LXng+4BDLSTPedtBFiVUlUPCG84MKzZr4juNCoQghkRQphdw3h+j+EaiMcokRFIMXTJuPpE0si+T6IURSJRKi9QElZViyAJlOW6O5aqdUwpGUmMFa8YVyJIDmXFeaS0ty86wUec8mCrylkex9B+EQvsKRpKTIwBhgICWxLCVdXp5KkTwFjLEIQnVJDsFJLce1gh+buqGl6slgg1xLNCJ6nc9UbZ23NZa61kBgC2tJTC9Ms5HgpkdqnKc6TOzNMxL2Ac1qiUugnGnYuJSy4dmafADVylhBPJeUIa1vdzh2RbQeKAMBABXyoAe+VACncvUZ2IhABoRpY3Q0hABXgeRQAqlGAAZ5QAgZGADgDQAPXl1EAJgJgBLRSoO0QAYfKAFUw3A0xADyqogdtix9xgHbQkRIe7yiAHh9QAQZqABzzWdgBF2LGIACHUO2AF+A-tz4waZRPUAA
 * */
