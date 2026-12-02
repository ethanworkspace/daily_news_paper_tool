# 論文 03：Enhancing the accuracy of drone sound detection using a deep transfer learning model

- 日期：2026-12-01
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：TELKOMNIKA (Telecommunication Computing Electronics and Control)
- Venue：TELKOMNIKA (Telecommunication Computing Electronics and Control)
- 發布時間：2026-12-01T00:00:00+00:00
- URL：https://doi.org/10.12928/telkomnika.v24i6.27036
- PDF：https://telkomnika.uad.ac.id/index.php/TELKOMNIKA/article/download/27036/12405
- DOI：10.12928/telkomnika.v24i6.27036
- arXiv：
- 影響指標：2yr_mean_citedness=2.50, h_index=53, i10_index=967 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: TELKOMNIKA (Telecommunication Computing Electronics and Control)
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://telkomnika.uad.ac.id/index.php/TELKOMNIKA/article/download/27036/12405
- 全文字數：57634（pages=14, ocr_pages=0）
- GitHub/Code：https://github.com/saraalemadi/DroneAudioDataset
- 配對 Repo：saraalemadi/DroneAudioDataset

## 摘要
Unmanned aerial vehicles (UAVs) are increasingly accessible, escalating risks from covert surveillance and hazardous material transport. Acoustic drone detection helps safeguard critical infrastructure. Prior studies employed convolutional neural network (CNN) or convolutional recurrent neural network (CRNN) models, while the impact of time-frequency front ends remains underexplored. This work compares the continuous wavelet transform (CWT) and short-time Fourier transform (STFT) front-ends with a pretrained GoogLeNet-based CNN. The synthetic minority over-sampling technique (SMOTE) addressed class imbalance, and on-the-fly image augmentations (mirroring, translation, rotation, and rescaling) were applied to enhance robustness against real-world variations. On a drone-activity audio dataset, hold-out validation over five independent runs shows that the STFT front-end achieves a mean accuracy of 98.21% ± 0.61% (95% confidence interval: [97.46%, 98.97%]), outperforming CWT (92.11%) and prior baselines such as STFT + CRNN (94.72% ± 1.36%). The gain of 1.83 percentage points over the best previous result, STFT + CNN (96.38% ± 0.69%), is statistically significant (t(4) = 6.73, one-sided p = 0.0013). Under additive noise, metrics degrade gradually from ~96.46% at low noise to ~90.49% at high noise. These results underscore the role of front-end selection and data augmentation, and provide a reproducible benchmark for acoustic UAV monitoring.

## 背景與目的
本研究主題為「Enhancing the accuracy of drone sound detection using a deep transfer learning model」。Unmanned aerial vehicles (UAVs) are increasingly accessible, escalating risks from covert surveillance and hazardous material transport. Acoustic drone detection helps safeguard critical infrastructure. Prior studies employed convolutional neural network (CNN) or convolutional recurrent neural network (CRNN) models, while the impact of time-frequency front ends remains underexplored. This work compares the continuous wavelet transform (CWT) and short-time Fourier transform (STFT) front-ends with a pretrained GoogLeNet-based CNN. The synthetic minority over-sampling technique (SMOTE) addressed class imbalance, and on-the-fly image augmentations (mirroring, translation, rotation, and rescaling 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
