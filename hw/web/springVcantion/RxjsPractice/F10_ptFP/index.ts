// const add = (a,b) =>a+b;

// const add = (num,data) =>num+data;

// 這是回傳一個fun 
// 延遲評估 ＝ 惰性求值
const add = (num) => {
    return (data)=>num+data;
}

// 用法：
const plusOne = add(1);
const pulsTwo = add(2);
const generateNextId = add(1);
const data = 1;
const plusOneRes = plusOne(data);
const pulsTwoRes = pulsTwo(data);
const nextId = generateNextId(data);
//console.log( add(1));

//計算n 次方
const power = (num) =>{
    return (data) => num**data;
}

//同時計算 2 3 次方
const forPower = (n : number) =>{
    return inputArray =>{
        return inputArray.map(item =>Math.pow(item,n));
    }
}

const  forPower2 = (num) =>{
    return inputArr => {
        return inputArr.map(item =>item**num);
    }
}
const ans2 = forPower2(3);
console.log(`${ans2([3,4,5])}`)
const ans = power(2);
console.log(`ans = ${ans(3)}`)