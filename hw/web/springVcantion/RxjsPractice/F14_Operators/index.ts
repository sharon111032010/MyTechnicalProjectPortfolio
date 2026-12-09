/*
********    RxJS Operators Overview
EMPTY 	發出 complete，不發出任何值。
of	    發出指定的值。
range	發出一段連續數字。
iif	    根據條件選擇不同 Observable。
throwError	發出錯誤，並結束。
ajax	發送 HTTP 請求，結果作為 Observable 資料。
*/
import { EMPTY, iif, range } from 'rxjs';
import { of } from 'rxjs';

// EMPTY 	發出 complete，不發出任何值。
EMPTY.subscribe(data => data => console.log(`empty 範例: ${data}`));
EMPTY.subscribe({
    next: data => console.log(`empty 範例: ${data}`),
    complete: () => console.log('empty 結束')
});

// of	    發出指定的值。
of(1).subscribe(data => console.log(`of 範例: ${data}`));
of(1, 2, 3, 4).subscribe(data => console.log(`of 範例: ${data}`));




// range	發出一段連續數字。
range(3, 4).subscribe(data => console.log(`range 範例: ${data}`));

const emitOneIfEven = (data) => {
    return iif(() => data % 2 === 0, of('Hello'), EMPTY);
};

emitOneIfEven(1).subscribe(data => console.log(`iif 範例 (1): ${data}`));
emitOneIfEven(2).subscribe(data => console.log(`iif 範例 (2): ${data}`));


const getData$ = 
    iif(() => isLoggedIn,

    iif(() => isAdminUser,
        of(testData), // 管理員：使用測試資料
        ajax('https://api.example.com/data').pipe( // 一般用戶：打 API
            catchError(() => throwError(() => new Error('API 錯誤')))
        )
    ),
    EMPTY // 沒登入：不做任何事
);
