import { BehaviorSubject, Subject } from "rxjs";

const source$ = new BehaviorSubject(0);
//  「最新狀態」 → 用 BehaviorSubject
//const source$ = new Subject();
//  「同時收到資料」 → 用 Subject
// const source$ = new ReplaySubject(3);
//  「幾筆歷史資料」 → 用 ReplaySubject

source$.subscribe(data => console.log(`第一次訂閱: ${data}`));

source$.next(1);
source$.next(2);

source$.subscribe(data => console.log(`第二次訂閱: ${data}`));

source$.next(3);
source$.next(4);

//console.log(`目前的內容為: ${source$.value}`);
source$.subscribe(data => console.log(`第三次訂閱: ${data}`));

source$.complete();

/**
 * 


// 每次訂閱要「重新跑流程」 → 用 Observable
class Student {
    private _score$ = new Subject();

    get score$() {
        return this._score$.asObservable();
    }

    updateScore(score) {
        if (score > 60) {
            this._score$.next(score);
        }
    }
}

const mike = new Student();

mike.score$.subscribe(score => {
    console.log(`目前成績：${score}`);
});

mike.updateScore(70); // 目前成績: 70
mike.updateScore(50); // (沒有任何反應)
mike.updateScore(80); // 目前成績: 80
// mike.score$.next(50); // (發生 error，next is not a function)



///////////////////////////////////////////////

//  「全部做完才送出一筆資料」 → 用 AsyncSubject
// Observable with async
const observableAsyncDemo = () => {
  const source$ = new Observable(subscriber => {
    console.log('stream 開始');
    subscriber.next(1);
    subscriber.next(2);
    subscriber.next(3);
    setTimeout(() => {
      subscriber.next(4);
      subscriber.complete();
      console.log('stream 結束');
    });
  });

  // 每次訂閱都是一次新的 stream
  source$.subscribe({
    next: data => console.log(`Observable 第一次訂閱: ${data}`),
    complete: () => console.log('第一次訂閱完成')
  });
  source$.subscribe({
    next: data => console.log(`Observable 第二次訂閱: ${data}`),
    complete: () => console.log('第二次訂閱完成')
  });
};
console.log('練習使用 new Observable 加上非同步範例');
observableAsyncDemo();


 */
/**
 * 
  const observableDemo = () => {
  const source$ = new Observable(subscriber => {
    console.log('stream 開始');
    subscriber.next(1);
    subscriber.next(2);
    subscriber.next(3);
    subscriber.next(4);
    console.log('stream 結束');
    subscriber.complete();
  });

  // 每次訂閱都是一次新的 stream
  source$.subscribe({
    next: data => console.log(`Observable 第一次訂閱: ${data}`),
    complete: () => console.log('第一次訂閱完成')
  });
  source$.subscribe({
    next: data => console.log(`Observable 第二次訂閱: ${data}`),
    complete: () => console.log('第二次訂閱完成')
  });
};
console.log('練習使用 new Observable');
observableDemo();
 */