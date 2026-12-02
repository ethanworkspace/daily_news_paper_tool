# 論文 05：Deep learning for the detection of melt ponds on sea ice from airborne infrared images

- 日期：2026-12-01
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Environmental Data Science
- Venue：Environmental Data Science
- 發布時間：2026-11-04T00:00:00+00:00
- URL：https://doi.org/10.1017/eds.2026.10072
- PDF：https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B6B8977E8C36E5B172B07FAF4DD96212/S2634460226100727a.pdf/div-class-title-deep-learning-for-the-detection-of-melt-ponds-on-sea-ice-from-airborne-infrared-images-div.pdf
- DOI：10.1017/eds.2026.10072
- arXiv：
- 影響指標：2yr_mean_citedness=4.09, h_index=23, i10_index=71 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Environmental Data Science
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1469（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Melt ponds are puddles of water on Arctic summer sea ice that play an important role in the Arctic climate system, mainly through their influence on the surface energy balance. The albedo of polar oceans is primarily determined by the area fractions of sea ice and darker open ocean. However, the presence of melt ponds also significantly reduces the reflective properties of sea ice. This allows more solar energy to be absorbed, accelerating regional ice melt in a phenomenon known as ice-albedo feedback. Despite their importance, there is a lack of observational datasets that explicitly parameterize melt ponds next to sea ice and open water, and the existing data are mainly based on optical imagery. In this study, we present a new helicopter-borne dataset based on (TIR) and employ a deep learning-based semantic segmentation approach to classify surface types (melt ponds, sea ice, and open water). We evaluate the performance of several model architectures: U-Net, UNet++, PSPNet, DeepLabV3+, SwinTransformer, SAM2-UNet, and AutoSAM. Among these models, UNet++ pre-trained on the AID dataset demonstrates the highest performance, achieving a melt pond (IoU) of 0.486, a sea ice IoU of 0.764, and an open water IoU of 0.660. Furthermore, we apply the most effective model to the datasets of five helicopter flights, resulting in (MPF) estimates with a bias of approximately 11%, which is higher than for melt pond classifications based on visible observations.

## 背景與目的
本研究主題為「Deep learning for the detection of melt ponds on sea ice from airborne infrared images」。Melt ponds are puddles of water on Arctic summer sea ice that play an important role in the Arctic climate system, mainly through their influence on the surface energy balance. The albedo of polar oceans is primarily determined by the area fractions of sea ice and darker open ocean. However, the presence of melt ponds also significantly reduces the reflective properties of sea ice. This allows more solar energy to be absorbed, accelerating regional ice melt in a phenomenon known as ice-albedo feedback. Despite their importance, there is a lack of observational datasets that explicitly parameterize melt ponds next to sea ice and open water, and the existing data are mainly based on optical im 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
