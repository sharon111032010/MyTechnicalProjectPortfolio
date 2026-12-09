import { ApplicationConfig, provideZoneChangeDetection } from '@angular/core';
import { provideRouter } from '@angular/router';

import { routes } from './app.routes';
import { provideHttpClient, withInterceptors } from '@angular/common/http';
import { ApiKeyInterceptor } from './interceptor/api-key-interceptor copy';
import { errorContext } from 'rxjs/internal/util/errorContext';
import { ErrorInterceptor } from './interceptor/error-interceptor';

export const appConfig: ApplicationConfig = {
  providers: [provideZoneChangeDetection({ eventCoalescing: true }), provideRouter(routes), provideHttpClient(withInterceptors([ApiKeyInterceptor,ErrorInterceptor]))],
};
