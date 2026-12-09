import { HttpEvent, HttpHandlerFn, HttpRequest } from "@angular/common/http";
import { Observable ,catchError, tap,throwError } from "rxjs";

export function ErrorInterceptor(req: HttpRequest<unknown>, next: HttpHandlerFn): Observable<HttpEvent<unknown>> {
    return next(req).pipe(
        catchError((error) => {
            if (error.status === 401) {
                // Handle unauthorized error
                console.error('Unauthorized access - perhaps redirect to login?');
                alert('Unauthorized access - please log in.');
            } else {
                // Handle other errors
                console.error('An error occurred:', error.message);
                alert(`An error occurred: ${error.message}`);
            }
            return throwError(() => error);
        })
    );
}