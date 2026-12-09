import {fromEvent,Subject} from "rxjs"

const youtuber$ = new Subject();

youtuber$.next(1);

const observerA = {
    next : id => {
        console.log(`我是觀察者 a ，我收到了影片 ${id} 上架通知了`);
    },
    error : () => {},

    complete :() => {} 
}

const observerASubcription = youtuber$.subscribe(observerA);
youtuber$.next(2);

const observerBSubcription = youtuber$.subscribe(id => {
    console.log(`我是觀察者 b ，我收到了影片 ${id} 上架通知了`);
})

youtuber$.next(3);

observerBSubcription.unsubscribe();

youtuber$.next(4);