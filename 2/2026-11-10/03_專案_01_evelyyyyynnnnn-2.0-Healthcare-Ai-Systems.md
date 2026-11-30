# GitHub 專案 01：evelyyyyynnnnn/2.0-Healthcare-Ai-Systems

- 日期：2026-11-10
- URL：https://github.com/evelyyyyynnnnn/2.0-Healthcare-Ai-Systems
- 描述：Machine learning and decision intelligence models designed to improve healthcare safety through clinical risk prediction and medical interaction analysis.
- Stars：0  |  Forks：38  |  Language：Python
- License：Apache-2.0
- Topics：- 更新時間：2026-11-10T00:23:36+00:00
- 更新時間：2026-11-10T00:23:36+00:00
- 論文層級：未對應論文
- 配對論文：https://doi.org/10.5281/zenodo.24094763
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
此專案構建醫療安全決策支援系統，透過整合運籌學、數學優化與應用 AI，針對臨床風險預測與醫療互動分析，提供可量測的校準與誤警報減少工具。目標使用者為醫院臨床醫師、護理人員、病患安全負責人以及研究開發者，核心問題在於降低因決策誤判導致的系統性後果，提升警報校準度、測試主群體分割影響、生理波形品質評估與同理心語言量測。

## 技術
專案主要以 Python 實作，使用 scikit-learn 的邏輯回歸與梯度提升樹（XGBoost/LightGBM）進行風險預測，並透過自行開發的 icuflow 包提供主群體分割、校準計算與匹配靈敏度警報比較的 CLI 工具。資料來源包括 PhysioNet MIMIC‑IV（ hypoxemia/hypotension）與 BIDMC（PPG 心率），處理流程倚賴 pandas、numpy 進行特徵工程，使用 matplotlib/seaborn 繪製校準曲線與誤警報圖，並透過 pytest 執行單元測試以確保結果可重現。

## 架構
每個子專案遵守統一目錄結構：src/ 放置資料前處理、特徵建模、模型訓練與評估腳本；data/ 存放原始 PhysioNet 資料與經過樣本切分的訓練/測試集；results/ 保存每次運行的最新指標（如 AUROC、期望校準錯誤、誤警報率）與對應的 run log；tests/ 包含單元與整合測試，驗證資料切分、校準計算與警報比較的正確性；website/ 用於產生說明文件與視覺化報告。資料流程以原始臨床紀錄為起點，經過清洗與特徵抽取後，依據任務分別進行（1）警報校準模型訓練與匹配靈敏度比較，（2）主群體分割與隨機列分割的 AUROC 對比，（3）PPG 訊號濾波、峰值偵測與心率估算，（4）對話斷詞、同理心詞彙加權與結構特徵融合，最終將評估結果寫入 results/ 供後續分析與檢驗。

## README 摘錄（節選）
```text
# 2.0 — Healthcare AI Systems
(https://github.com/evelyyyyynnnnn/2.0-Healthcare-Ai-Systems/actions/workflows/tests.yml)
(https://doi.org/10.5281/zenodo.24094763)
Clinical decision-support and patient-safety systems. This repository carries the Healthcare Safety pillar of the endeavor.
Part of a five-repository portfolio on one theme: **optimization-driven,
system-level decision frameworks** —
integrating operations research, mathematical optimization and applied AI — for
domains where a wrong decision carries systemic consequences. The three pillars
are financial stability, healthcare safety and secure digital infrastructure.
| | |
|---|---|
| Projects with measured results | **4 of 4** |
| Tests across the four suites | **126** |
| Running on real third-party data | **4 of 4** |
| Most recent reportable run | 2026-09-06 |
> "Measured" means: original work, a stated method, real data at a stated
> scale, a measured result, and a README a reviewer can follow. Counts exclude
> duplicates, forks of third-party work, retired projects, and asset-only
> folders.
```
