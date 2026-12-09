import { from, Subject } from "rxjs";

type Observer = {
    notify: (id: number) => void;
};


const observerA ={
    notify:id =>{
        console.log(`我是觀察者 a ，我收到了影片 ${id} 上架通知了`);
    }
};
const observerB = {
    notify : id => {
        console.log(`我是觀察者 b ，我收到了影片 ${id} 上架通知了`);
    }
}

const youtuberSubject = {
    observers: [] as Observer[], // 明確指定型別
    notifyObservers:id =>{
        youtuberSubject.observers.forEach(observer => {
            observer.notify(id);
        });
    },
    addObserver: observer =>{
        console.log("加入觀察者")
        youtuberSubject.observers.push(observer);
    },
    deleteObserver: observer =>{
        youtuberSubject.observers = youtuberSubject.observers.filter(
            obs => obs!==observer
        );
    }
};
console.log("start");

youtuberSubject.notifyObservers(1);

youtuberSubject.addObserver(observerA);

youtuberSubject.notifyObservers(2);

youtuberSubject.addObserver(observerB);

youtuberSubject.notifyObservers(3);

youtuberSubject.deleteObserver(observerB);

youtuberSubject.notifyObservers(4);
// const youtuber$ = new Subject();
// youtuber$.next(1);