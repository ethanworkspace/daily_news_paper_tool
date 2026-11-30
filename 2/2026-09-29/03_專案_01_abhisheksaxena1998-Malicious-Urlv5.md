# GitHub 專案 01：abhisheksaxena1998/Malicious-Urlv5

- 日期：2026-09-29
- URL：https://github.com/abhisheksaxena1998/Malicious-Urlv5
- 描述：A multi-layered and multi-tiered Machine Learning security solution, it supports always on detection system, Django REST framework used, equipped with a web-browser extension that uses a REST API call.
- Stars：0  |  Forks：20  |  Language：Python
- License：- Topics：api, chrome-extension, cybersecurity, data-science, database, deep-learning, django, django-rest-framework, hacktoberfest, heroku, html5, javascript, json, machine-learning, phishing, phishing-attacks, phishing-detection, phishing-websites, python, sqlite3
- Topics：api, chrome-extension, cybersecurity, data-science, database, deep-learning, django, django-rest-framework, hacktoberfest, heroku, html5, javascript, json, machine-learning, phishing, phishing-attacks, phishing-detection, phishing-websites, python, sqlite3
- 更新時間：2026-04-08T16:47:29+00:00
- 論文層級：未對應論文
- 配對論文：- 品質分數：7/10 [implementation_signals, stale_backfill]
- 品質分數：0/10 [implementation_signals, stale_backfill]

## 在做什麼
此專案提供多層次、多階層的機器學習惡意網址偵測方案，包含基於 Django REST Framework 的網頁應用、Chrome 擴充套件與 Android App，透過即時 API 呼叫判斷輸入網址是否為釣魚或惡意站點，目標使用者為一般上網者、資安人員與開發者，解決線上交易與瀏覽時遭受網路詐騙的問題。

## 技術
主要使用 Python 3、Django 與 Django REST Framework 建置後端 API，資料庫採用 SQLite3，機器學習模型以 scikit-learn 或深度學習框架（依專案 Topics 中的 deep-learning、machine-learning）訓練，前端以 HTML5、JavaScript 實現，Chrome 擴充套件透過 AJAX 呼叫 REST API，Android 端亦以同樣方式取得偵測結果，部署曾於 Heroku 與 IBM Cloud 示範。

## 架構
系統架構分為四層：(1) 使用者介面層，包含 Django 渲染的網頁、Chrome 擴充套件與 Android App；(2) API 服務層，由 Django REST Framework 提供的 /predict/ 端點接收 URL 參數；(3) 模型推論層，後端載入預訓練的惡意網址分類模型，提取 URL 特徵（如字元頻率、域名特徵等）進行二元分類；(4) 資料儲存層，使用 SQLite3 記錄查詢紀錄與模型元資料。使用者輸入網址後，前端經由非同步請求送至 API，API 呼叫模型得到惡意/合法標籤並回傳 JSON，前端依結果顯示警示或安全提示。若 README 未明確說明模型特徵與訓練流程，則此部分為基於專案 Topics 的合理推斷。

## README 摘錄（節選）
```text
```text
```
