import { Observable } from 'rxjs';
import { share } from 'rxjs/operators';

const source$ = new Observable(subscriber => {
    console.log('stream');
    setTimeout(() => subscriber.next(1), 100);
    setTimeout(() => subscriber.next(2), 200);
    setTimeout(() => subscriber.next(3), 300);
    setTimeout(() => {
        subscriber.next(4);
        subscriber.complete();
        console.log('steam end');
    }, 400);
});

const hotSource$ = source$.pipe(
    share(),
);

setTimeout(() => {
    hotSource$.subscribe(data => console.log(`第一次訂閱: ${data}`));

    setTimeout(() => {
        hotSource$.subscribe(data => console.log(`第二次訂閱: ${data}`));
    }, 200);
}, 1000);
