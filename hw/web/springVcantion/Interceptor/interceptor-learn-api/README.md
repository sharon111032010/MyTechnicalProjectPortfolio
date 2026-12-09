# Interceptor Learn API

簡單的 Express API，用於練習 Angular Interceptor

## 啟動伺服器

```bash
npm start
```

伺服器將在 `http://localhost:3000` 啟動

## API 清單

### 1. 登入 API
- **方法**: POST
- **路由**: `/login`
- **請求體**:
  ```json
  {
    "username": "admin",
    "password": "123"
  }
  ```
- **成功回應** (200):
  ```json
  {
    "success": true,
    "apiKey": "abc1234567"
  }
  ```
- **失敗回應** (401):
  ```json
  {
    "success": false,
    "message": "帳號或密碼錯誤"
  }
  ```

### 2. 取得使用者清單 API
- **方法**: GET
- **路由**: `/users`
- **請求標頭**: `x-api-key: <your-api-key>`
- **成功回應** (200):
  ```json
  {
    "success": true,
    "data": [
      { "id": 1, "name": "Alice", "email": "alice@example.com" },
      { "id": 2, "name": "Bob", "email": "bob@example.com" },
      { "id": 3, "name": "Charlie", "email": "charlie@example.com" }
    ]
  }
  ```
- **無效 API Key 回應** (401):
  ```json
  {
    "success": false,
    "message": "缺少或無效的 API Key"
  }
  ```

### 3. 權限驗證失敗 API
- **方法**: GET
- **路由**: `/unauthorized`
- **回應** (401):
  ```json
  {
    "success": false,
    "message": "權限不足"
  }
  ```

### 4. 伺服器錯誤 API
- **方法**: GET
- **路由**: `/error`
- **回應** (500):
  ```json
  {
    "success": false,
    "message": "伺服器發生錯誤"
  }
  ```

## 測試帳號

- **帳號**: admin
- **密碼**: 123

## 使用範例

### 1. 先登入取得 API Key
```bash
curl -X POST http://localhost:3000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"123"}'
```

### 2. 使用 API Key 取得使用者清單
```bash
curl -X GET http://localhost:3000/users \
  -H "x-api-key: <your-api-key>"
```

### 3. 測試權限驗證失敗
```bash
curl -X GET http://localhost:3000/unauthorized
```

### 4. 測試伺服器錯誤
```bash
curl -X GET http://localhost:3000/error
```
