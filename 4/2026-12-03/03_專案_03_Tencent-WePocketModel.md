# GitHub 專案 03：Tencent/WePocketModel

- 日期：2026-12-03
- URL：https://github.com/Tencent/WePocketModel
- 描述：A compact, unified multimodal model family with a single shared vision–language backbone, built for on-device and in-app intelligence.
- Stars：556  |  Forks：14  |  Language：Python
- License：NOASSERTION
- Topics：embedding, generation, jev, multimodal-models, unified-model, vision-language-model
- 更新時間：2026-12-02T23:37:38+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2611.27365
- 品質分數：9/10 [paper_paired, implementation_signals]

## 在做什麼
WePocketModel 是一個統一的多模態模型家族，提供 2B 與 4B 兩種規模，以單一共享視覺‑語言骨幹同時支援圖文檢索（表示）、圖像理解與生成（生成）以及選項判斷、評分與二元決策（決策）三大能力，旨在讓開發者在手機、邊緣裝置或應用內部署一個緊湊模型，取代多個專門模型，降低記憶體佔用與系統複雜度。

## 技術
該專案以 Python 實作，基於 Hugging Face Transformers 與 GGUF/MLX 運行時，採用單一共享的視覺‑語言 Transformer 骨幹（2B/4B 參數），採用 MGVB 多粒度視覺預算、ULKD 統一列表式知識蒸餾 與 SEMO 穩定高效多任務優化 三個設計來調和不同任務的視覺粒度、監督形式與損失尺度；支援 BF16 權重、LoRA 微調，並在 CPU、CUDA GPU 與 Apple Silicon (MLX) 上進行推理，提供嵌入、生成與決策三種介面。

## 架構
WePM 的核心是一個共享的視覺‑語言 Transformer 骨幹，外掛兩個可學習的特殊 token：E slot 用於產生 L2‑正規化的多模態嵌入，J slot 用於產生決策的候選 logits。在推理時，圖像先經視覺編碼器產生 patch token，經 MGVB 按全域、區域與細緻三層視覺預算分配後送入語言骨幹；根據任務選擇性附加 E 或 J slot，或直接進行自回歸生成。訓練採用 ULKD 從兩個凍結的專任教師模型蒸餾知識，並透過 SEMO 以固定任務權重與曝光排程進行逐批次前向/反向傳播，梯度累積後一次優化更新，這樣在不改變參數的情況下對齊不同任務的視覺證據、學習信號與優化動態。

## README 摘錄（節選）
```text
Unified Pocket Models for In-App Multimodal Intelligence
WePocketModel (WePM)
WePM 1.0
Overview &nbsp;·&nbsp; Get started &nbsp;·&nbsp; Resources &nbsp;|&nbsp; 中文 · English
## News
- **2026-12-01** · WePM now supports LoRA fine-tuning (finetune/) for a single task, and our cumulative downloads have passed **15k**.
- **2026-11-25** · WePM 1.0 2B (https://huggingface.co/tencent/WePocketModel1.0-2B-MLX) and 4B (https://huggingface.co/tencent/WePocketModel1.0-4B-MLX) now support MLX inference on Apple silicon.
- **2026-11-24** · WePM featured by Syncedreview (JiQiZhiXin) (https://mp.weixin.qq.com/s/uh-WMe_btZcI2qzNl7WOww) and now available on ModelScope (https://www.modelscope.ai/collections/WeChat-Vision/WePocketModel).
- **2026-11-23** · **WePM 1.0 is now open source.** Download the 2B and 4B model weights (#model-weights) in Transformers and GGUF formats, try the inference quick start (#quick-start), and read the technical report (https://arxiv.org/abs/2611.27365).
## Model Introduction
On-device AI applications rarely depend on a single capability. A personal assistant may need multimodal retrieval to find local content, generation to understand and respond, and decision making to route the next action. Deploying a separate specialist for each path duplicates vision encoders and language backbones, increasing resident memory, system complexity and the cost of keeping intelligence always available on device.
** WePM** is a unified multimodal model family with **2B and 4B** variants, designed around a different principle: one compact vision–language backbone should support multiple capability families without sacrificing their individual quality. A single set of parameters provides:
- **Representation** — L2-normalized multimodal embeddings for image retrieval, text retrieval and candidate ranking.
- **Generation** — OCR, image captioning, visual question answering, summarization and assistant responses.
- **Decision** — typed outputs for option selection, ordinal scoring and binary judgment.
In BF16, the shared 4B backbone occupies approximately 8 GB of weight memory. More importantly, it replaces several independently resident models with one common foundation for local multimodal applications.
### Reconciling Conflicts in a Unified Model
Simply mixing heterogeneous tasks does not make them compatible. WePM identifies conflicts at three levels: different tasks require different visual granularity, their datasets provide different forms of supervision, and their losses operate at different scales and training rhythms. WePM reconciles these conflicts with three complementary components:
- **MGVB (Multi-Granularity Visual Budgeting)** organizes visual evidence into global, regional and fine-grained token banks under a fixed total visual-token budget. Regional and fine-grained selection is conditioned on available textual context, with a query-independent fallback when no text is provided, enabling complementary evidence across spatial scales.
- **ULKD (Unified Listwise Knowledge Distillation)** supplements native generation and embedding supervision using two frozen capability-specific teachers. It combines on-policy token-level KL distillation along student-generated trajectories with candidate-list KL distillation and projected representation alignment, transferring complementary soft supervision into one shared student.
- **SEMO (Stable and Efficient Multitask Optimization)** combines fixed task-loss weights with predefined task-exposure schedules to control each task’s contribution to the joint update. It executes sequential batch-wise forward/backward passes at unchanged model parameters, releasing each computation graph after backward and accumulating gradients before one joint optimizer update, preserving the specified joint gradient while reducing activation memory.
Together, these designs align visual evidence, learning signals and optimization dynamics within one compact backbone. Inference shares one vision encoder and
```
