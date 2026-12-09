/*
1. 創建一個interface，取名為student，裡面需要包含
name:string,
age:number,
hasBook:boolean

*/
interface student {
    name:string,
    age:number,
    hasBook:boolean;
  };
  //2. 創建一個interface, 取名為teacher，裡面需要name,age,hasCar
  interface teacher{
      name:string,
    age:number,
    hasCar : boolean;
  };
  //3.用繼承的方式寫出以上兩個interface
  interface studentHasId extends student{
    id :number;
  };
  interface teacherHasId extends teacher{
    id:number;
  };
  
  // 生成學生及老師的變數陣列
  const s1:student[]=[
    {
      name: "Mary",
      age: 12,
      hasBook: true
    },
    {
      name: "Tom",
      age: 14,
      hasBook: false
    },
    {
      name: "Jan",
      age: 20,
      hasBook: false
    }
  ];
  const t1:teacher[]=[
    {
    name: "Mimi",
    age: 40,
    hasCar: false
    },
    {
    name: "Jim",
    age: 30,
    hasCar: true
    },
    {
    name: "Jane",
    age: 25,
    hasCar: false
    },
  ];
  
  //4. 用foreach 將每筆資料新增id 
  let o =0;// 我不知道怎麼家變數在forEach 只好先加在外面 
  const s2:studentHasId[]=[];
  const Q4_4 = s1.forEach((res)=>{
    const s_temp:studentHasId={
      id: 0,
      name: "",
      age: 0,
      hasBook: false
    };
    for(let i =0;i<s1.length;i++){
      s_temp.id=o;
      s_temp.age=res.age;
      s_temp.hasBook=res.hasBook;
      s_temp.name=res.name;
    }
    s2.push(s_temp);
  o++;
  });
  console.log("把id加在學生上");
  console.log(s2);
  
  o=0;
  const t2:teacherHasId[]=[];
  const Q4_4_2 = t1.forEach((res) =>{
    const t_temp:teacherHasId={
      id: o,
      name: res.name,
      age: res.age,
      hasCar: res.hasCar
  }
    o++;
    t2.push(t_temp);
  });
  console.log("4把id加在老師上");
  console.log(t2);
  
  //5. 用filter 過濾有沒有書本的學生
  const Q4_5=s2.filter((res)=>{
    return res.hasBook != true;
  });
  console.log("5用filter 過濾有沒有書本的學生");
  console.log(Q4_5);
  
  //6. 用filter 過濾有沒有車的老師
  const Q4_6=t2.filter((res)=>{
    return res.hasCar != true;
  });
  console.log("6用filter 過濾有沒有車的老師");
  console.log(Q4_6);
  
  //7. 用map 將age 加上6歲，並過濾沒有大於18歲的，學生及老師皆要
  const Q4_7_1_temp= s2.map((res)=>{return res.age+6});
  const Q4_7_1=Q4_7_1_temp.filter( (res)=> res >18);
  console.log("7用map 將age 加上6歲 並過濾沒有大於18歲的學生")
  console.log(Q4_7_1);
  
  const Q4_7_2=t2.map( (res) => {
    return res.age+6
  }).filter((res)=>res>18);
  console.log("7用map 將age 加上6歲 並過濾沒有大於18歲的老師")
  console.log(Q4_7_2);
  /*
  
  
  
  
  然後搞清楚==以及=== 
  */
/**
 * https://www.typescriptlang.org/zh/play?#code/PQKgUAjAdABIrkqC+9QAHKGgFAlgOwC4FMBOAZgIYDGOgMP+BryoLAqgXQ4DOWArgCY7bmCHEYEbpgAOmCBkYFBlQNQqYDEQC2OAFyM8mAOYAaMEQUyMTCQCN8KgBZF6AIQD2pgNbTt5gDY4iGMGBDAwmXIVI4YjVuywYAG8wGBhxKVkseQxlUJg1DS1dPBUwwxNzKxtTe0cAbjAAX0LgYAAmWERUD3xiMiUYGlpcUn18Lj5+CJwlRKUMgGEiPHdsOu8YVpJ2vBCwsJ6omLiwxOlNHT14oZGYaRgcvIxCkrAygGYoQApXQB8-QH8jQBC3QE7TQHh9QGvtQC-FQFO5QCg5QEtFdDjLxkMaeeo+PxsbAACSMAEkWDAcAAPXAYFj0XzMaFYeYwNBIjbJfCnQq1EE+aazOH0RHItHsTFTBwzfD4wnErZ4MnOMowQD4roAEI0AHtoCwBTyoBAAMA1HqPQBR0YAPU0AxmmAdCUwCRTBhGL4IFF-NgANoAXQAvAb4vjFpIZDAAEQAWRGAE9bWkFusYBBym70kYzJYDtEmDh4kU3ZbwtaDraACqmCSu+JrdQHCAAFh9MAy-qsMGItnoIbCYYtScjkTtAClHImFgkUzBygAGTPZrIHfOF0NgI2FDVawJYXXU-DGs2lq0Vh1oCRoWv1m1pls7IzDPAdogFoswEthfFLKsz+cei7L330NeBvDB0Ph+IH23VjA4Y8N8oAVjdu3Xec3XeLKi9nywBprA1wEKYeCsvoMCAOA6gDz1oAYt6AOMxgCZpoADaaAHkahIwGA9iBKYMAmk2+T8oAiEaALBygCn7oAygmAHAGgA9eYAbdqKoAFOoQXgACibQwIAV8qAL6agASioABUqsYAaJrcLh-bavQ5R6ritKImOxp9pq2oAIppgA+mmRE6lAHHcTMAAUxlQfQACUJoAHz4tJgT0FpuASAADvJASKSwJoRpyMBngsD7zsmNr+eeOYbluoaFGEHHGfhBJESRaAADz0NA9ixFg+j5GgADUuUWRGjnOS5UCEiapjRQsxU4K5UCJCa5n1eoVVhDVdVtpYjU4PQUCdRYrW+E5tWlT03W9T0VVFPEslQC5TD0PoxntS5FmFKY+WnGt6pqbkOBQLYpgKMZtqAFFGhKiWKvy2tt0l7QdR3LeU21gKYxGqQOUxySOeCecpQH2TAmk6Vp5R6UOBmQUZS1mT1FlEbZ8SA1gw2udIP2ed5Za+aYmYHk1PSZh6TX9GW34HE137FPEG25VVWCVPNi3GSjJXbUUt27fYD3HbaabnSwokytdnNavdh3HQzL1lO+YEEGgtieDAgByCYAf-aAJDmgBJNurgAfZoANOaPGKO2fcD74mrN8uK-gpnmVZiNhFBzB4BgMCU36WQwAAhCaUzXjgW0ffQ4uPba77gQrStq1rusG2KN2B8Hx2m9LwAAGxyxH+Aqxr2uAFNxjwysbGnaanJoMwZmd4DbcM2fijtMM7rs9X1q57N7vvBgHReJydqfh1beDZ9H+cyvH3fcxLxnA6nKcAOxgRIRAuXBiQwMJvyp4ATtbkIAZHJq9rgDkmoAPaYQAAHJvjzkGKUrSoAYW78EXgTA7PWkQKjLk+7Ni8udXlm1-XjcSbqFyqnDmgcn7aRfhAE0z9X7vwrgPYyMBYZ-2sk3LE1kz6iyDhPEOs9rjfxXuoNeG9N4wD3qrQ+J9z6GwFDdce+1J6wIgC9QGsDyhl0qN-JBKD4Y2WCPEABLsgE4BAcUCyCDPC-ztuZTBp9sE91tPgwhsFV7ry3uQ-e6tj5nwvqPCyDCeZT0gaDbaoBnAWMAGyOgAY-UAHgmgBQO0AFqWJoTTfHFC4n2LhgBAA
 */