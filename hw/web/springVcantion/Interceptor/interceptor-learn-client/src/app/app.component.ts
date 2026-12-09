import { HttpClient } from '@angular/common/http';
import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, CommonModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent {
  private http = inject(HttpClient);
  private apiServer = 'http://localhost:3000';
  title = 'interceptor-learn-client';
  responseData: any = null;
  errorMessage: string = '';
  localStorage = localStorage;

  /**
   * 登入 - 帳號 admin、密碼 123，回傳 API Key
   */
  login() {
    const params = { username: 'admin', password: '123' };
    this.http.post(`${this.apiServer}/login`, params).subscribe({
      next: (res: any) => {
        localStorage.setItem('apiKey', res.apiKey);
        this.responseData = res;
        this.errorMessage = '';
        console.log('登入成功，API Key:', res.apiKey);
      },
      error: (err: any) => {
        this.errorMessage = '登入失敗';
        console.error('登入失敗:', err);
      }
    });
  }

  /**
   * 取得使用者清單 - 需驗證 Header 是否有傳 API Key
   */
  getUsers() {
    this.http.get(`${this.apiServer}/users`).subscribe({
      next: (res: any) => {
        this.responseData = res;
        this.errorMessage = '';
        console.log('取得使用者清單成功:', res);
      },
      error: (err: any) => {
        this.errorMessage = `錯誤 (${err.status}): 缺少或無效的 API Key`;
        console.error('取得使用者清單失敗:', err);
      }
    });
  }

  /**
   * 權限驗證失敗 API - 狀態碼固定回傳 401
   */
  testUnauthorized() {
    this.http.get(`${this.apiServer}/unauthorized`).subscribe({
      next: (res: any) => {
        this.responseData = res;
        this.errorMessage = '';
      },
      error: (err: any) => {
        this.errorMessage = `權限驗證失敗 (狀態碼: ${err.status})`;
        console.error('權限驗證失敗:', err);
      }
    });
  }

  /**
   * Server error API - 狀態碼固定回傳 500
   */
  testServerError() {
    this.http.get(`${this.apiServer}/error`).subscribe({
      next: (res: any) => {
        this.responseData = res;
        this.errorMessage = '';
      },
      error: (err: any) => {
        this.errorMessage = `伺服器錯誤 (狀態碼: ${err.status})`;
        console.error('伺服器錯誤:', err);
      }
    });
  }
}
