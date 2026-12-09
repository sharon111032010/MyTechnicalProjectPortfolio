import {fromEvent, Subject }from 'rxjs' ;
import { filter, map, scan } from 'rxjs/operators' ;

fromEvent<MouseEvent>(document, 'click')
    .pipe(
        scan((acc, event) => {
            return {count : acc.count+1 ,event}
        },
        {count :0,event:null as MouseEvent | null}),
        filter(({count}) => count % 2 === 0),
        map(({event}) => {
            return {x : event!.x ,y : event!.y}
        })
    )
    .subscribe(({x,y}) => {
        console.log(`x: ${x}, y: ${y}`);
    })

const source = new Subject();
source.next("Hello");
source.next("World");
if(false){
    source.error("Error");
}
source.complete();

