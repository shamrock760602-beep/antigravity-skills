# GAS 後端範本與前端 CORS 防雷寫法

## 1. Google Apps Script (`Code.gs`) 標準範本
1. 建立新的 **Google 試算表**，建立兩個工作表：
   - `Subscribers`：欄位 `Timestamp | Name | Email | Topic | Status`
   - `Issues`：欄位 `IssueDate | Subject | Summary | Link | Sent`
2. 開啟試算表「擴充功能 ➔ Apps Script」，貼上以下程式碼：

```javascript
function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);
    const email = (data.email || "").trim().toLowerCase();
    const name = (data.name || "讀者").trim();
    const topic = (data.topic || "一般訂閱").trim();

    if (!email || !email.includes("@")) {
      return jsonResponse({ ok: false, error: "Invalid email" });
    }

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName("Subscribers");
    sheet.appendRow([new Date(), name, email, topic, "active"]);

    return jsonResponse({ ok: true, message: "Subscribed" });
  } catch (err) {
    return jsonResponse({ ok: false, error: err.message });
  }
}

function sendWeeklyNewsletter() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const subSheet = ss.getSheetByName("Subscribers");
  const issueSheet = ss.getSheetByName("Issues");

  const subs = subSheet.getDataRange().getValues().slice(1);
  const issues = issueSheet.getDataRange().getValues();

  for (let i = 1; i < issues.length; i++) {
    const [issueDate, subject, summary, link, sent] = issues[i];
    if (String(sent).toUpperCase() === "YES" || !subject) continue;

    subs.forEach(([ts, name, email, topic, status]) => {
      if (status === "active" && email) {
        const body =
          `${name} 您好：\n\n` +
          `本期電子報重點摘要：\n${summary}\n\n` +
          `完整閱讀連結：${link}\n`;
        MailApp.sendEmail(email, subject, body);
      }
    });

    issueSheet.getRange(i + 1, 5).setValue("YES");
    break;
  }
}

function jsonResponse(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
```

## 2. 前端 `fetch()` CORS 防雷寫法
Google Apps Script Web App 跨網域呼叫時，一律使用 `text/plain;charset=utf-8` 作為 `Content-Type` 以通過瀏覽器 CORS 並相容 GAS `302` 轉址（GAS `e.postData.contents` 仍可直接 `JSON.parse`）：

```javascript
const GAS_WEBAPP_URL = "https://script.google.com/macros/s/YOUR_DEPLOY_ID/exec";

async function submitToGas(payload) {
  const res = await fetch(GAS_WEBAPP_URL, {
    method: "POST",
    headers: { "Content-Type": "text/plain;charset=utf-8" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    throw new Error(`GAS HTTP error: ${res.status}`);
  }
  return res.json();
}
```
