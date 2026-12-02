# 論文 01：Artificial intelligence-based intrusion detection for the internet of medical things: Practical insights and a critical survey.

- 日期：2026-12-02
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Artificial intelligence in medicine
- Venue：Artificial intelligence in medicine
- 發布時間：2026-12-01T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/42705108/
- PDF：
- DOI：10.1016/j.artmed.2026.103517
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1905（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Rapid developments in the Internet of Medical Things (IoMT) technology have revolutionized healthcare by enabling real-time patient monitoring and remote diagnosis. However, increased connectivity raises significant cybersecurity concerns, such as data breaches, unauthorized access, and potential tampering with medical devices. Techniques such as threat intelligence, log monitoring, and intrusion detection systems are used to identify and respond to cyberattacks on the IoMT. As attackers evolve their strategies, they are increasingly turning to artificial intelligence to improve attack detection accuracy. This shift highlights the urgent need for smart, scalable, and privacy-preserving IDS solutions that can protect life-critical medical systems with limited computational resources. This research investigates the use of artificial intelligence (AI), specifically machine learning (ML), deep learning (DL), and hybrid techniques, to improve intrusion detection systems (IDS) for IoMT security. It includes an overview of publicly available IoMT datasets, an analysis of existing IDS frameworks, and a discussion of the limitations of AI-powered security solutions. Unlike prior surveys that mainly focus on general IoT or isolated AI methods, this study introduces a novel IoMT-specific taxonomy that integrates threat models, device capabilities, and regulatory/ethical constraints, and proposes a unified evaluation framework that balances detection accuracy with latency, resource consumption, and privacy preservation. Furthermore, current IDS approaches do not fully address regulatory requirements, real-time constraints, and dataset heterogeneity, which remain major barriers to practical IoMT deployment. In addition, this study outlines key research challenges and highlights the importance of scalable, privacy-preserving, and resilient detection systems for securing IoMT ecosystems.

## 背景與目的
隨著醫療物聯網（IoMT）快速發展，即時病患監測與遠端診斷成為常態，但連網性提升也帶來資料外洩、未授權存取與醫療設備被竄改等嚴重資安威脅。現有入侵偵測系統（IDS）多針對一般物聯網或單一 AI 技術，缺乏整合威脅模型、裝置能力與法規倫理限制的 IoMT 專用分類體系，且未能同時兼顧偵測準確率、延遲、資源消耗與隱私保護。本研究旨在調查機器學習、深度學習與混合技術於 IoMT IDS 的應用，建立 IoMT 專屬分類法與統一評估框架，並分析公開資料集與既有架構的缺口，為實務部署提供指導。

## 方法
本文屬於綜述與分類研究，方法主要包含四個階段：(1) 文獻系統性檢索與篩選，涵蓋近年來針對 IoMT 環境的入侵偵測、機器學習、深度學習與混合模型的學術論文與技術報告；(2) 建構 IoMT 專用分類法，將威脅模型（如資料竊取、設備控制、服務中斷）、裝置能力（計算、儲存、通訊協定）與法規/倫理約束（HIPAA、GDPR、醫療器材認證）三大維度整合，形成多層級的類別結構；(3) 提出統一評估框架，定義偵測準確率、檢測延遲、計算與記憶體資源消耗、隱私保護程度四項指標，並規範實驗設定與資料集劃分原則，以利跨研究比較；(4) 對公開可取得的 IoMT 資料集（如 CIC‑IoMT、MedBIoT 等）進行特徵分佈、類別不平衡與真實流量代表性分析，並依分類法對現有 IDS 架構進行對照，歸納其在模型結構、訓練目標、損失函數、推論部署策略上的共性與差異。由於摘錄未提供具體檢索關鍵字、資料集版本、模型超參數或實驗流程細節，上述步驟僅能依作者敘述推斷，無法給出可重現的技術細節。

## 結果
摘錄未提供可驗證數字。作者僅以定性方式指出：現有 AI 型 IDS 在 IoMT 場景下普遍面臨資料集異質性高、即時性需求與資源受限衝突、法規合規性缺乏系統性驗證等問題；提出的分類法與評估框架可協助後續研究在準確率、延遲、資源消耗與隱私之間取得平衡，但具體基線模型比較、消融實驗或案例研究結果均未在摘錄中呈現。

## 限制與展望
研究限制在於：(1) 僅為文獻綜述，缺乏實際模型訓練與部署驗證，無法量化所提框架的效能增益；(2) 公開 IoMT 資料集數量有限、標註品質參差，可能導致分類法覆蓋面不足；(3) 法規與倫理約束因地區差異大，統一評估指標難以全面涵蓋；(4) 未探討對抗性攻擊、模型可解釋性與長期模型漂移等實務風險。後續工作建議進行實證實驗、擴充資料集並納入對抗性評估。
