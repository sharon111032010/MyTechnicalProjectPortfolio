//正常寫法
const dataArr =['a','b','c'];
for (let i = 0; i <dataArr.length;i++){
    console.log(dataArr[i]);
}

const createEvenOddIterator = (data : any[])=>{
    let nextIndex = 0 ;

    return {
        hasNext:() => {
            return nextIndex <data.length;
        },
        next :() => {
            const currentIndex = nextIndex;
            nextIndex +=2 ;
            if(nextIndex >= data.length && nextIndex %2 ==0){
                nextIndex =1;
            }
            return data[currentIndex];
        }
    }
}

const iterator = createEvenOddIterator(['a','b','c','d']);
console.log("原始資料");
console.log("開始走訪");
while(iterator.hasNext()){
    const value =iterator.next();
    console.log(value);
}
console.log("結束走訪");




for (let item of dataArr){
    console.log(item);
}



const createEvenOddIterator2 = (data:any[]) => {
    let nextIndex = 0 ;
    return {
        [Symbol.iterator]:()=>{
            return {
                next: () =>{
                    const currentIndex = nextIndex;
                    nextIndex +=2;
                    //回到奇數的第一個位置 
                    if(nextIndex >= data.length && nextIndex %2 ==0){
                        //陣列第一個會是零 所以從一開始
                        nextIndex =1;
                    }

                    //還有沒有東西可以判斷
                    if(currentIndex < data.length){
                        return {
                            value: data[currentIndex],
                            done :false
                        };
                    }else{
                        return {
                            done :true
                        };
                    }
                }
            }
        }
    }
}


console.log("開始走訪");
for (let item of createEvenOddIterator2(['a','b','c','d','e'])){
    console.log(item);
}

console.log("結束走訪");
console.log([...createEvenOddIterator2(['a','b','c','d','e'])]);