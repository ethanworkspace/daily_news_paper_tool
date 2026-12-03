# 論文 03：High-Throughput Screening of Photocatalytic Metal-Organic Frameworks for CO2 Reduction Using Relational Data Extraction and Hierarchical Machine Learning.

- 日期：2026-12-03
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Journal of the American Chemical Society
- Venue：Journal of the American Chemical Society
- 發布時間：2026-12-02T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43123083/
- PDF：
- DOI：10.1021/jacs.6c14994
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1885（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Photocatalytic carbon dioxide reduction (CO2RR) over metal-organic frameworks (MOFs) is governed by both framework features and reaction conditions, which complicate catalyst discovery and render general design rules difficult to establish. In this study, we develop a synergistic machine-learning workflow to integrate literature data extraction, electronic-property prediction, and hierarchical classification for prioritizing MOF photocatalysts. First, a literature-derived record-level data set containing catalyst compositions, structural descriptors, reaction conditions, and catalytic outcomes was curated through large language model (LLM)-assisted relation extraction followed by manual verification. Then, a transfer-learning crystal graph convolutional neural network (CGCNN) model was trained for band gap prediction at the Heyd-Scuseria-Ernzerhof screened hybrid functional (HSE06) level, achieving a mean absolute error (MAE) of 0.31 eV against reference HSE06 calculations. Subsequently, a physically constrained multitask framework was employed to predict electron affinity (EA) and ionization potential (IP) for thermodynamic prescreening. Three record-level classifiers were constructed for activity screening (C1), performance classification (C2), and product selectivity prediction (C3). When applied to the Computation-Ready, Experimental (CoRE) MOF database under standardized gas- and liquid-phase inference settings, the workflow prioritized 639 primary candidates, with most assigned to CO formation. Probability calibration and applicability-domain analysis further identified 166 of these candidates (25.98%) as a more stringent calibrated, in-domain subset. Overall, this study provides a practical data-driven workflow for condition-resolved prioritization of MOF photocatalysts and analysis of descriptor-level trends associated with photocatalytic CO2RR.

## 背景與目的
光觸媒二氧化碳還原（CO2RR）在金屬有機框架（MOFs）上同時受框架結構與反應條件影響，導致催化劑發現困難且難以建立通用設計規則。現有研究多缺乏系統性文獻資料萃取、電子結構預測與條件解析的整合流程。本文旨在建立一個協同機器學習工作流，結合大型語言模型輔助關係抽取、遷移學習晶體圖卷積神經網絡（CGCNN）預測 HSE06 能隙、物理約束多任務預測電子親和能（EA）與電離能（IP），以及三層級記錄分類器（活性篩選 C1、性能分級 C2、產物選擇性 C3），實現條件解析的 MOF 光觸媒優先排序與描述符趨勢分析。

## 方法
1. 文獻資料建構：利用 LLM 執行關係抽取，從文獻中獲取催化劑組成、結構描述子、反應條件與催化結果，經人工驗證形成記錄級資料集。2. 能隙預測模型：採用遷移學習的 CGCNN，以 HSE06 混合泛函計算結果為標籤訓練，達到平均絕對誤差 0.31 eV。3. 熱力學預篩選：建立物理約束的多任務框架，同步預測 EA 與 IP，作為光觸媒熱力學可行性判斷依據。4. 階層分類器：依記錄級標籤訓練三個分類器——C1 判斷是否具光觸媒活性、C2 區分高/低性能、C3 預測主要產物（如 CO、CH₄ 等）。5. 大規模篩選：將工作流應用於 CoRE MOF 資料庫，在標準化氣相與液相推論設定下進行推論，獲得 639 個主要候選材料。6. 機率校準與適用域分析：對分類器輸出進行機率校準並評估適用域，進一步挑選出 166 個（25.98%）經校準且落於適用域內的嚴格候選子集。關鍵差異在於將文獻關係抽取、遷移學習能隙預測、物理約束多任務與條件解析的階層分類整合為單一可執行流程。

## 結果
工作流在 CoRE MOF 資料庫上產出 639 個主要候選材料，絕大多數被歸類為生成 CO。經機率校準與適用域分析後，獲得 166 個（佔 25.98%）校準後且位於適用域內的嚴格候選子集。CGCNN 能隙預測在 HSE06 基準上達到 MAE 0.31 eV。定性上，研究展示了條件解析的優先排序能力，並揭示了與光觸媒 CO2RR 相關的描述符趨勢。

## 限制與展望
資料來源僅限於文獻記錄，可能存在報導偏誤與覆蓋不全；人工驗證規模有限，難以保證全資料集品質。遷移學習模型性能依賴源域資料分佈，若目標 MOF 化學空間差異大則預測可靠度下降。三個分類器訓練標籤數量與類別平衡度未揭露，可能影響泛化能力。適用域分析僅針對 CoRE 資料庫與標準化氣/液相條件，實際反應環境（如光源、壓力、共催化劑）未涵蓋。機率校準假設模型不確定性估計可靠，若校準集不具代表性則可能高估信心。後續研究可擴充實驗數據、引入更多反應條件變數、進行實驗驗證並探索主動學習迭代優化。
