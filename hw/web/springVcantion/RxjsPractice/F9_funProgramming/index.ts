
//奇怪的部分先不用管
/;lsjfslfsjfsjfjdff/
//這是什麼？
/*
這張在說明 fun 的寫法 ＝> funcational progrrramming 
有三種 
1. 一般寫法
2. lambda 寫法
3. 宣告寫法 -> 善用map 之類的 
*/
// 神奇寫法 // 重複執行 func  
function repeatTwice(func){
    func();
    func();
}
repeatTwice(()=> console.log("Hi!"));
const data = [1,2,3,4,5,6,7,8,9,10];
let sum0 =0;
const sumEvenSquare = ()=>{
    for (let item of data){
        if(item%2==0){
            sum0+=item**2;
        }
    }

}
sumEvenSquare(); //220
console.log(sum0);
sumEvenSquare(); //440
console.log(sum0);


//QA 會造成 sum 有問題 會一直被累加 

/;lsjfslfsjfsjfjdff/
//這是什麼？

//alert(sum);

const sumEvenSquare2 =(dataArray :number[]) =>{
    let innerSum ={
        value :0 
    };

    for (let item of data){
        if(item%2==0){
            innerSum.value+=item**2;
        }
    }

    return innerSum;
}


const sum1 =sumEvenSquare2([...data]);
console.log(sum1.value);
const sum2 =sumEvenSquare2([...data]);
console.log(sum2.value);



const plusOne = (value:number) => value +1;
document.querySelector('#plusOneBtn')?.addEventListener('click',()=>{
    const input = + (document.querySelector('#val')as HTMLInputElement).value;

    const output = plusOne(input);

    document.querySelector('#result')!.innerHTML = output.toString();
});


const sum3 =(processFn:(input:number)=> number,inputArray:number[]) =>{

    let result = 0;
    for(let item of inputArray){
        result+=processFn(item);
    }

    return result;

}

const sumEvenSquares = (item: number)=>{
    return item % 2 === 0 ? item * item  :0 ;
};
//const sumEvenSquare3 = sum3(sumEvenSquare);