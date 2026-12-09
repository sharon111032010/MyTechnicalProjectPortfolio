import { HttpEvent, HttpHandlerFn, HttpRequest } from "@angular/common/http";
import { Observable } from "rxjs";

export function ApiKeyInterceptor(req: HttpRequest<unknown>, next: HttpHandlerFn): Observable<HttpEvent<unknown>> {
    const apiKey = localStorage.getItem('apiKey');
    if(apiKey) {
        const cloned = req.clone({
            setHeaders: {
                'x-api-key': `${apiKey}`
            }
        });
        return next(cloned);
    }
    console.log(req.url);
    return next(req);
}