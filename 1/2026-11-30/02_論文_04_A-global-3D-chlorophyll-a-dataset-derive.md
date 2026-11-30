# 論文 04：A global 3D chlorophyll a dataset derived from multimodal deep learning reconstruction

- 日期：2026-11-30
- 來源層級：Tier 1（頂級期刊）（海事）
- 期刊/會議/來源：Earth system science data
- Venue：Earth system science data
- 發布時間：2026-11-23T00:00:00+00:00
- URL：https://doi.org/10.5194/essd-18-8757-2026
- PDF：https://essd.copernicus.org/articles/18/8757/2026/essd-18-8757-2026.pdf
- DOI：10.5194/essd-18-8757-2026
- arXiv：
- 影響指標：2yr_mean_citedness=17.69, h_index=197, i10_index=1761 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Earth system science data
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://essd.copernicus.org/articles/18/8757/2026/essd-18-8757-2026.pdf
- 全文字數：121409（pages=26, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Chlorophyll a (Chl a) is a key variable for characterizing marine phytoplankton biomass and upper-ocean biogeochemical variability. Existing global products are generally limited to the ocean surface and therefore cannot adequately resolve subsurface vertical structure. In this study, a multimodal Profile-Surface Transformer (PST) framework was developed by integrating Biogeochemical-Argo (BGC-Argo) Chl a profiles, Core-Argo temperature-salinity profiles, and satellite-derived surface Chl a to reconstruct the three-dimensional (3D) vertical structure of Chl a from 10 to 500 m depth. A global monthly mean 3D Chl a dataset at 1° spatial resolution for January 2005–June 2025 was subsequently constructed. Evaluation of the dataset demonstrates that PST exhibits robust stability and effective profile reconstruction capability across various generalization scenarios. The coefficients of determination under random split, year-based split, and spatial cross-validation are 0.89, 0.87, and 0.86 ± 0.01, respectively. Furthermore, independent external validation using ship-based observations confirms that the model maintains good generalization performance across different observing systems. The constructed dataset successfully reproduces known global patterns of Chl a vertical structure and its subsurface chlorophyll maximum (SCM), as well as their seasonal variability. Variability in SCM depth is primarily characterized by regionally heterogeneous redistribution superimposed on a persistent zonal background, rather than by a pronounced monotonic change in the global mean depth. Overall, the constructed long-term 3D Chl a dataset integrates surface observations and discrete biogeochemical profiles, delivering a new observationally constrained global product. This dataset is well-suited for studies on the vertical ecological structure of phytoplankton, long-term ocean biogeochemical variability, and the responses of upper-ocean ecosystems to climate change. The dataset is publicly available from Zenodo (Meng et al., 2026a) at https://doi.org/10.5281/zenodo.22726410.

## 背景與目的
葉綠素 a (Chl a) 是表徵海洋浮游植物生物量與上層生物地球化學變異的關鍵變數。現有全球產品多侷限於海面，無法解析次表層垂直結構，特別是副葉綠素最大值 (SCM) 的分布與季節演變。BGC-Argo 提供稀疏但直接的 Chl a 剖面，Core-Argo 則擁有密集的溫鹽剖面，衛星 MODIS 提供海面 Chl a。如何將這三種模態整合為全球一致、長期的 3D Chl a 產品，是本研究要解決的核心問題。本文旨在開發多模態 Profile-Surface Transformer (PST) 架構，融合上述觀測，重建 10–500 m 深度的全球月平均 3D Chl a 數據集 (2005–2025)，並以觀測約束提升垂直結構的物理合理性。

## 方法
問題設定：輸入為共置的 BGC-Argo Chl a 剖面 (目標)、Core-Argo 溫鹽剖面 (物理載體) 與 MODIS 海面 Chl a (輔助表層資訊)；輸出為 10–500 m 深度的垂直 Chl a 分布。整體架構：提出 Profile-Surface Transformer (PST)，採用雙分支編碼器分別處理剖面序列 (溫鹽、Chl a) 與海面網格資料，再經由跨模態注意力機制融合，解碼器輸出垂直 Chl a 剖面。核心模組：剖面分支使用 1D Transformer 編碼垂直序列特徵；海面分支以 2D 卷積或 Transformer 提取空間特徵；融合層透過交叉注意力將海面資訊注入剖面表示，捕捉表層生物量對次表層結構的調控。資料前處理：Chl a 取 log10 變換以緩解長尾分布；BGC-Argo 經品質控制保留 109,083 剖面，Core-Argo 保留 2,816,143 剖面；MODIS 8 天合成產品重採樣至 0.25°，再為每個 Argo 剖面提取局部海面值。訓練目標：以重建觀測 Chl a 剖面為監督訊號，採用回歸損失 (具體損失函數與優化器設定摘錄未說明)；訓練樣本由三模態共置對構成。推論流程：訓練完成後，將模型應用於完整 Core-Argo 網絡 (僅需溫鹽剖面與海面 Chl a) 推論缺失 Chl a 剖面，再以空間插值 (1°×1° 月平均網格) 生成最終 3D 產品。關鍵差異：相較既有區域性或單模態方法，PST 同時整合稀疏生物地球化學剖面、密集物理剖面與衛星表層資訊，實現全球一致、長期的格網化 3D 重建。

## 結果
內部驗證顯示 PST 在隨機分割、年份分割與空間交叉驗證下的決定係數 (R²) 分別為 0.89、0.87 與 0.86 ± 0.01，展現穩健的泛化能力。獨立船基觀測驗證確認模型在不同觀測系統間仍保持良好表現。重建產品成功再現全球已知的 Chl a 垂直結構與 SCM 分布及其季節變異。SCM 深度變異主要呈現區域性異質重分布疊加於持續的緯向背景，而非全球平均深度的單調趨勢。摘錄未提供更詳細的定量指標 (如 RMSE、偏差) 或各海域分項統計。

## 限制與展望
資料層面：BGC-Argo 空間覆蓋仍稀疏，品質控制後樣本可能存在區域偏差；Core-Argo 雖密集但缺乏生物地球化學變數，模型需從物理代理推斷 Chl a；衛星海面資料受雲污染與近岸干擾影響。方法層面：PST 架構細節 (如層數、注意力頭數、損失函數) 摘錄未揭露，難以評估模型複雜度與過擬合風險；垂直解析度固定於 10–500 m，無法捕捉更淺或更深結構。評估層面：僅報告 R² 與定性一致性，缺乏誤差分布、極端事件、長期趨勢不確定性的量化分析。部署層面：產品解析度 1° 月平均，可能平滑中小尺度特徵。後續研究可擴展更高時空解析度、納入更多生物地球化學變數、探討氣候變遷下的 SCM 系統性響應。
