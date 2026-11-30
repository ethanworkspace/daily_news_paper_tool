# GitHub 專案 01：csvl/SEMA

- 日期：2026-10-08
- URL：https://github.com/csvl/SEMA
- 描述：SEMA is based on angr, a symbolic execution engine  used to extract API calls. Especially, we extend ANGR with strategies to create representative signatures based on System Call Dependency graph (SCDG). Those SCDGs can be exploited in machine learning modules to do classification/detection.
- Stars：0  |  Forks：25  |  Language：Python
- License：BSD-2-Clause
- Topics：angr, binary-analysis, classification, concolic-execution, ctf, cybersecurity, detection, linux, malware, malware-analysis, malware-detection, malware-research, python, reverse, reverse-engineering, sema, static-analysis, symbolic, symbolic-execution, windows
- 更新時間：2026-10-08T12:54:10+00:00
- 論文層級：未對應論文
- 配對論文：https://doi.org/10.1007/978-3-031-31108-6
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
SEMA 是一個基於 angr 符號執行引擎的惡意程式分析工具鏈，目標使用者為惡意程式分析師、安全研究員與逆向工程師。它從標記好的惡意程式二進位檔中提取 API 呼叫及其參數，構建系統呼叫依賴圖（SCDG），利用圖挖掘與機器學習（SVM + 圖核）產生族群特徵簽名，以進行惡意程式的分類與偵測。

## 技術
該專案主要使用 Python 實作，核心依賴 angr 進行符號執行以擷取系統呼叫及其參數；透過啟發式圖構建方法產生 SCDG；使用 gspan 挖掘最大公共子圖，計算相似度；分類階段採用支援向量機（SVM）搭配 INRIA 圖核或 Weisfeiler‑Lehman 圖核；此外提供 SemaWebApp 網頁介面來管理實驗與視覺化結果，並透過 pre‑commit、Makefile 與 GitHub Actions 確保程式碼品質與自動化測試。

## 架構
工作流程如下：首先收集標記好的惡意程式二進位檔作為輸入；使用 angr 對每個二進位檔進行符號執行，在符號執行過程中記錄所有系統呼叫及其參數；根據預設的停止條件結束符號執行後，以系統呼叫為節點、共享參數為邊構建 SCDG；對同一家族的多個 SCDG 進行圖挖掘（gspan）提取最大公共子圖作為族群簽名；當需分類新樣本時，先為其產生 SCDG，然後利用相似度計算（子圖佔比）或 SVM + 圖核進行分類；整個流程可透過 SemaWebApp 網頁應用啟動與監控，並提供 Makefile 指令簡化操作。

## README 摘錄（節選）
```text
# :skull_and_crossbones: SEMA :skull_and_crossbones:
```
