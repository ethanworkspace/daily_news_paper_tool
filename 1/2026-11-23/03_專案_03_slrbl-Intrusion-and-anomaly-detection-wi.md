# GitHub 專案 03：slrbl/Intrusion-and-anomaly-detection-with-machine-learning

- 日期：2026-11-23
- URL：https://github.com/slrbl/Intrusion-and-anomaly-detection-with-machine-learning
- 描述：Unsupervised, AI-augmented detection of attacks in application logs.
- Stars：175  |  Forks：74  |  Language：Ruby
- License：MIT
- Topics：agentic-ai, ai, artificial-intelligence, cybersecurity, detect-intrusions, infosec, intrusion-detection, llm, log-analysis, machine-learning
- 更新時間：2026-10-29T17:26:10+00:00
- 配對論文：https://doi.org/10.7910/dvn/3qbyb5
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
《Webhawk/Catch 3.0》是一個無監督學習的 AI 輔助工具，專門從應用程式日誌（如 HTTP 存取記錄）中自動發掘可能的攻擊痕跡。它不依賴預先定義的規則，而是將日誌條目轉換為數值特徵，使用 PCA 降維後以 DBSCAN 進行聚類，將異常點標記為可疑入侵。偵測結果會傳送至使用者選擇的 LLM（透過 Ollama）進行深度分析並產出可執行的建議，同時提供網頁介面與 API 讓 SOC 人員檢視、管理及將結果匯入現有的 SIEM 系統。適合需要自動化威脅偵測與分析的安全運營團隊。

## 技術
專案主要使用 Ruby 構建網頁介面與部分後端服務，偵測引擎與代理程式則以 Python 實作，負責日誌讀取、特徵抽取（PCA）、聚類（DBSCAN）與結果傳送。特徵工程採用 scikit-learn 的 PCA，聚類採用 DBSCAN 演算法。分析階段呼叫 Ollama 運行的大型語言模型（如 granite4:latest 與 tev1:0.8b）進行 Agentic AI 推理，產出自然語言說明與建議。透過 Docker Compose 部署三個核心服務：偵測 API、網頁應用與 Ollama 服務；每個受監控主機上安裝的輕量級代理程式（需 Python 3）將本地日誌經 HTTP POST 傳送至偵測 API。此外，專案提供 RESTful API 供外部系統（如 SIEM）整合，並支援自訂設定檔調整聚類參數。

## 架構
系統架構採用微服務式的 Docker Compose 部署模式，包含三個主要容器：偵測引擎（Webhawk API）負責接收日誌、進行特徵轉換、PCA 降維與 DBSCAN 聚類，將異常點標記為事件並寫入資料庫或直接推送至網頁介面；Ollama 容器運行兩個語言模型（granite4:latest 與 tev1:0.8b），供偵測引擎在偵測完成後呼叫以取得分析與建議；網頁應用容器提供使用者介面，讓分析師登入、檢視事件、觸發重新分析及匯出報告。每個受監控主機上部署的輕量級代理程式（Python script）讀取本機日誌檔案，透過 HTTP POST 將日誌傳送至偵測 API 的 /scan 端點；代理程式可設定目標主機 IP 與埠號，預設使用 127.0.0.1:8000。資料流程為：日誌 → 代理程式 → 偵測 API（特徵抽取 → PCA → DBSCAN → 異常標記） → （若有異常）呼叫 Ollama LLM → 產出分析結果 → 寫入資料庫並推送至網頁 UI → 分析師檢視。若未發現異常（單一簇），則不產出事件。整個流程皆透過 Docker Compose 一鍵啟動，且支援透過環境變數或設定檔調整聚類參數（如 min_samples、eps）與選擇的 LLM 模型。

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
