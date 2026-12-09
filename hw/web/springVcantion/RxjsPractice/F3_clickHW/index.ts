import { fromEvent, Subject } from 'rxjs';
import { filter } from 'rxjs/operators';
const startButton = document.querySelector('#startBtn');
const countButton = document.querySelector('#countBtn');
const errorButton = document.querySelector('#errorBtn');
const completeButton = document.querySelector('#completeBtn');

const statusLabel = document.querySelector('#status');
const countLabel = document.querySelector('#count');
const evenCountLabel = document.querySelector('#evenCount')

//計數器的值
let counter = 0;
//自訂 Subject 通知計數器值 改變
let counter$: Subject<number>;

//計數器的值 => 如我加上$ 表示 這是個 是 可以被觀察的 observable 物件  

fromEvent(startButton!, 'click').subscribe(() => {

    counter$ = new Subject();
    counter = 0;

    statusLabel!.innerHTML = '目前狀態: 開始計數...';

    // 訂閱 counter$ 並顯示目前的 計數器值
    // counter$.subscribe(data => {
    //     countLabel.innerHTML = `目前計數：${data}`;

    //     if(data % 2 === 0){
    //         evenCountLabel.innerHTML = `偶數計數: ${data}`;
    //     }
    // });

    counter$.subscribe(data => {
        countLabel!.innerHTML = `目前計數：${data}`;
    });

    counter$.pipe(filter(data => data % 2 == 0)).subscribe(data => {
        evenCountLabel!.innerHTML = `偶數計數：${data}`;
    });

    // const evenCounter$ = counter$.pipe(filter(data => data % 2 === 0));
    // evenCounter$.subscribe(data => {
    //     evenCountLabel.innerHTML = `偶數計數：${data}`;
    // });
    console.log("start");



    counter$.subscribe({
        next: () => {
            console.log("next")
        },
        error: (msg) => {
            statusLabel!.innerHTML = `目前狀態: 錯誤訊息-> ${msg} 程式結束`;
        },
        complete: () => {
            statusLabel!.innerHTML = '目前狀態: 完成';
            console.log("111111")
        }
    })

    counter$.next(counter);

});

fromEvent(countButton!, 'click').subscribe(() => {
    counter$.next(++counter);
})

fromEvent(errorButton!, 'click').subscribe(() => {
    const reson = prompt("請輸入錯誤訊息");
    counter$.error(reson || 'error');
})

fromEvent(completeButton!, 'click').subscribe(() => {
    console.log("2")
    counter$.complete();
    console.log("333")

})







