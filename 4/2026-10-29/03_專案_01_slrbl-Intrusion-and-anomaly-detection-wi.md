# GitHub 專案 01：slrbl/Intrusion-and-anomaly-detection-with-machine-learning

- 日期：2026-10-29
- URL：https://github.com/slrbl/Intrusion-and-anomaly-detection-with-machine-learning
- 描述：Unsupervised, AI-augmented detection of attacks in application logs.
- Stars：0  |  Forks：74  |  Language：Ruby
- License：MIT
- Topics：agentic-ai, ai, artificial-intelligence, cybersecurity, detect-intrusions, infosec, intrusion-detection, llm, log-analysis, machine-learning
- 更新時間：2026-10-29T17:26:10+00:00
- 論文層級：未對應論文
- 配對論文：https://doi.org/10.7910/dvn/3qbyb5
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
Webhawk 是一個無監督機器學習工具，專為分析應用程式日誌（如 HTTP 存取記錄）而設計，透過 PCA 特徵提取與 DBSCAN 聚類辨識異常點，再利用選擇的 LLM 進行深度分析並提供可執行的建議。其主要使用者為安全運營中心（SOC）人員與資安工程師，旨在減少依賴規則的攻擊偵測負擔。

## 技術
專案主要語言為 Ruby（倉庫語言），但偵測引擎與端點代理均使用 Python 3 實作，依賴 scikit-learn 進行 PCA 特徵轉換與 DBSCAN 密度聚類。偵測完成後會呼叫本地 Ollama 服務運行使用者指定的 LLM（例如 granite4:latest）與 JEV 模型，以產生分析報告與建議。系統透過 Docker Compose 組織三個服務：偵測 API、Ollama 模型容器與網頁 UI，並提供 RESTful API 接收日誌與回報事件。

## 架構
架構由四個主要模組組成：(1) 端點代理（webhawk_agent）負責讀取本機日誌並經 HTTP POST 送至偵測 API 的 /scan 端點；(2) 偵測 API（Webhawk）接收日誌後執行前處理、PCA 特徵提取與 DBSCAN 聚類，將被標記為異常的日誌條目發送至 Ollama 服務進行 LLM 驅動的深度分析；(3) Ollama 容器運行指定的 LLM 與 JEV 模型，回傳分析結果給偵測 API；(4) 網頁 UI（Webhawk web application）在 http://localhost:8080 提供分析師介面，接收偵測 API 透過內部 API 發送的事件，並可將事件轉發至既有的 SIEM 系統。所有服務透過 Docker Compose 一鍵啟動，日誌流程為：端點 → 偵測 API → Ollama LLM → 偵測 API → UI。

## README 摘錄（節選）
```text
# Webhawk/Catch 3.0
Unsupervised, AI-augmented detection of attacks in application logs.
Presented at Black Hat Arsenal USA 2023 (docs/blackhat/BHUS23-PPT-Arsenal-Slide-Webhawk-WD_v3.pdf), Black Hat Arsenal USA 2025, and DEF CON Labs Bahrain 2025.
Author: Walid Daboubi (https://github.com/slrbl)
```
