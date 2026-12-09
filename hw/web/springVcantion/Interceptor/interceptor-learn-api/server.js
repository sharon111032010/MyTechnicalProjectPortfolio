const express = require('express');
const cors = require('cors');

const app = express();
const PORT = 3000;

// 中介軟體
app.use(cors());
app.use(express.json());

// 簡單的 API Key 存儲 (模擬資料庫)
const apiKeys = new Set();

// 使用者資料 (模擬資料庫)
const users = [
  { id: 1, name: 'Alice', email: 'alice@example.com' },
  { id: 2, name: 'Bob', email: 'bob@example.com' },
  { id: 3, name: 'Charlie', email: 'charlie@example.com' }
];

// 產生隨機 API Key
function generateApiKey() {
  return Math.random().toString(36).substring(2, 12);
}

// 1. 登入 API - 帳號 admin、密碼 123，回傳 API Key
app.post('/login', (req, res) => {
  const { username, password } = req.body;

  if (username === 'admin' && password === '123') {
    const apiKey = generateApiKey();
    apiKeys.add(apiKey);
    return res.json({ success: true, apiKey });
  }

  res.status(401).json({ success: false, message: '帳號或密碼錯誤' });
});

// 2. 取得使用者清單 API - 需驗證 Header 是否有傳 API Key
app.get('/users', (req, res) => {
  const apiKey = req.headers['x-api-key'];

  if (!apiKey || !apiKeys.has(apiKey)) {
    return res.status(401).json({ success: false, message: '缺少或無效的 API Key' });
  }

  res.json({ success: true, data: users });
});

// 3. 權限驗證失敗 API - 狀態碼固定回傳 401
app.get('/unauthorized', (req, res) => {
  res.status(401).json({ success: false, message: '權限不足' });
});

// 4. Server error API - 狀態碼固定回傳 500
app.get('/error', (req, res) => {
  res.status(500).json({ success: false, message: '伺服器發生錯誤' });
});

// 啟動伺服器
app.listen(PORT, () => {
  console.log(`伺服器已啟動，監聽端口 ${PORT}`);
  console.log('測試用帳號: admin / 密碼: 123');
});
