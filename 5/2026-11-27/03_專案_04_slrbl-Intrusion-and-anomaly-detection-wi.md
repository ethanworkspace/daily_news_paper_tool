# GitHub 專案 04：slrbl/Intrusion-and-anomaly-detection-with-machine-learning

- 日期：2026-11-27
- URL：https://github.com/slrbl/Intrusion-and-anomaly-detection-with-machine-learning
- 描述：Unsupervised, AI-augmented detection of attacks in application logs.
- Stars：175  |  Forks：74  |  Language：Ruby
- License：MIT
- Topics：agentic-ai, ai, artificial-intelligence, cybersecurity, detect-intrusions, infosec, intrusion-detection, llm, log-analysis, machine-learning
- 更新時間：2026-10-29T17:26:10+00:00
- 配對論文：https://doi.org/10.7910/dvn/3qbyb5
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
Webhawk/Catch 3.0 是一個無監督學習結合 AI 增強的應用程式日誌入侵與異常偵測工具，目標使用者為資安運營中心 (SOC) 分析師、安全工程師與 DevOps 團隊。它透過將原始日誌轉換為數值特徵、使用 PCA 降維及 DBSCAN 群聚演算法，自動發現可能代表攻擊痕跡的異常點，再利用選擇的大型語言模型 (LLM) 進行深度分析並提供可執行的建議，同時提供網頁介面與 API 方便檢視與整合至現有的 SIEM 生態系統。

## 技術
技術實現方面，專案主要使用 Ruby 構建網頁介面與 API 框架，偵測引擎與代理人則以 Python 3 實作，負責日誌讀取、特徵轉換、PCA 降維與 DBSCAN 群聚；異常點送至 Ollama 容器內的大型語言模型 (如 granite4:latest、tev1:0.8b) 進行 Agentic AI 風格的深度分析與建議生成；透過 Docker Compose orchestrate 三個服務：偵測 API、Ollama 與網頁應用；代理人可部署於各主機，經 HTTP 將日誌傳送至偵測 API 的 /scan 端點；設定透過 webhawk/settings.conf 調整 PCA 參數、DBSCAN 的 eps 與 min_samples 等。

## 架構
系統架構採用微服務與容器化設計。核心由三個 Docker 服務組成：(1) Webhawk 偵測 API (監聽 8000)，接受經代理人或手動上傳的日誌，先將原始文字編碼為數值向量，接著執行 PCA 特徵提取，再使用 DBSCAN 演算法進行密度基礎群聚，將被標記為噪聲的點視為潛在攻擊痕跡；(2) Ollama 服務 (監聽 11434) 負責執行使用者選擇的 LLM 與 JEV 模型，接收偵測 API 送出的異常點摘要，產生可讀的分析報告與行動建議；(3) Webhawk 網頁應用 (監聽 8080) 提供分析師介面，顯示來自 API 的事件，支援帳號建立、事件檢視與手動標記。代理人安裝於每個需要監控的主機，讀取指定日誌檔（如 Apache access log），透過 HTTP POST 至 http://<docker-host>:8000/scan 將日誌傳送給偵測 API；掃描完成後，API 會將事件寫入網頁應用的事件端點 (/api/v1/incidents)。此外，偵測 API 也可直接對接現有的 SIEM 或其他安全平台，作為事件來源。所有服務透過 docker-compose.yml 統一啟動，設定檔 webhawk/settings.conf 用於調整特徵抽取與群聚參數。若 README 未明確說明某些內部細節（例如特徵編碼具體欄位），則以上描述為基於可見內容的合理推斷。

## README 摘錄（節選）
```text
# Webhawk/Catch 3.0
Unsupervised, AI-augmented detection of attacks in application logs.
Presented at Black Hat Arsenal USA 2023 (docs/blackhat/BHUS23-PPT-Arsenal-Slide-Webhawk-WD_v3.pdf), Black Hat Arsenal USA 2025, and DEF CON Labs Bahrain 2025.
Author: Walid Daboubi (https://github.com/slrbl)
## Abstract
Webhawk is an ML/AI powered detection tool designed to automatically identify attack traces in application logs (Eg: HTTP) without relying on preset rules. Using unsupervised machine learning, Webhawk groups log entries into clusters and detects outliers that may indicate potential attack traces. After detection, Webhawk leverages Agentic AI to provide detailed analysis and actionable recommendations.
Webhawk comes with a user-friendly web interface. Webhawk UI allows SOC team members to easily manage and review the detections. Detection results can also be fed to your existing SOC ecosystem (Eg: SIEM) thanks to the builtin API.
## Technical details
Webhawk transforms raw logs into numerical data and applies Principal Component Analysis (PCA) to extract the most relevant features (such as user-agent, IP address, and the number of transmitted parameters). It then uses the DBSCAN (Density-Based Spatial Clustering of Applications with Noise) algorithm to cluster log lines and identify anomalous points, which may represent potential attack traces.
Advanced users can fine-tune Webhawk through a set of configuration options that optimize the clustering algorithm—for example, by adjusting the minimum number of points per cluster or the maximum distance between points within the same cluster.
Once detections are complete, the results are sent to an LLM of your choice for in-depth analysis and actionable recommendations. Webhawk leverages agentic AI design patterns to ensure that the insights and suggestions delivered to users provide meaningful, real-world value.
To get data from your endpoints, Webhawk provide an agent that your can easily deploy on every endpoint. Once launched, this agent gets logs from the concerned file and transmit them to the detection engine via the API.
The tool is easy to deploy using Docker Compose, which simplifies the installation of the three main components: the detection engine, the web application, and the LLM services.
## Production setup
Production runs three Docker services on one server, plus an agent on each machine that holds logs. The detection API receives logs, Ollama runs the models, and the web application is where analysts review incidents.
Docker and Docker Compose are required on the server. Python 3 is required on each endpoint that runs the agent.
### Configure the detection engine
Create the configuration before the first build. The image copies `webhawk/` at build time, so a file created later is not included until you build again.
[code block omitted]
The template is already set for Docker Compose:
- `[LLM]` and `[JEV]` call Ollama at `http://ollama:11434`
- `[WEBAPP]` posts incidents to `http://webhawk_ui:8080/api/v1/incidents`
- `[LLM]` `model` is `granite4:latest`
- `[JEV]` `jev` is `tev1:0.8b`
`ollama_starter.sh` pulls those two models when the Ollama container starts. If you choose another analysis model, put the same name in `webhawk/settings.conf` and in `ollama_starter.sh`.
### Start the services
From the repository root:
[code block omitted]
The services listen on:
- analyst UI: `http://localhost:8080`
- detection API: `http://localhost:8000`
- Ollama: `http://localhost:11434`
The first start downloads `granite4:latest` and `tev1:0.8b`. Wait until the Ollama logs list both models and the UI is accepting connections before you send logs.
#### Webhawk
The detection API. It accepts an Apache access log and writes the incidents to the UI.
#### Ollama
Runs the analysis model and the JEV model.
#### Webhawk web application
The UI where analysts review incidents.
### Open the analyst UI
Open `http://localhost:8080` and create an account. The application has no default user.
###
```
