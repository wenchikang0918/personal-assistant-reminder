# 個人助理排程提醒系統

## 架構
Notion（輸入事項）→ Railway（每分鐘排程）→ Discord（推送提醒）

---

## 一、建立 Notion 資料庫

在 Notion 新增一個資料庫，欄位如下：

| 欄位名稱 | 類型    | 說明             |
|----------|---------|------------------|
| 事項     | Title   | 要做什麼         |
| 日期時間 | Date    | 幾號幾點（必須包含時間） |
| 提早提醒 | Select  | 準時 / 提早15分鐘 / 提早30分鐘 / 提早1小時 |
| 已提醒   | Checkbox| 系統自動勾選，勿手動修改 |

> ⚠️ Select 欄位的選項名稱必須完全一致：準時、提早15分鐘、提早30分鐘、提早1小時

---

## 二、取得 Notion Token & Database ID

1. 前往 https://www.notion.so/my-integrations
2. 建立新的 Integration，複製 **Internal Integration Token**
3. 在你的資料庫頁面右上角 → 「...」→「連結到」→ 選擇剛建立的 Integration
4. 複製資料庫 URL 中的 ID（32碼英數字）

---

## 三、取得 Discord Webhook URL

1. 在 Discord 選擇一個頻道（建議建立專屬的 #提醒 頻道）
2. 頻道設定 → 整合 → Webhooks → 新增 Webhook
3. 複製 Webhook URL

---

## 四、部署到 Railway

1. 將此專案推送到 GitHub
2. 在 Railway 建立新專案，連結 GitHub repo
3. 在 Railway 設定以下環境變數：

```
NOTION_TOKEN=secret_xxxxxxxx
NOTION_DATABASE_ID=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/xxxxx/xxxxx
```

4. Deploy，Railway 會自動執行 `python main.py`

---

## 五、使用方式

在 Notion 資料庫新增一筆資料：
- 事項：打電話給客戶
- 日期時間：2026/06/28 14:00
- 提早提醒：提早15分鐘
- 已提醒：（不用動）

系統會在 **13:45** 自動發送 Discord 提醒。
