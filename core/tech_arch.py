"""以真實 GitHub AI repo 為唯一錨點產生繁體中文技術拆解。

內容僅由 tools/data/tech_anchor_registry.json 的 GitHub API metadata 與 README
推導；GitHub 連結只放參考來源，內文以 owner/repo 標註錨點，不嵌入網址。
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "tools" / "data" / "tech_anchor_registry.json"

TITLE_OVERRIDES = {
    "blakeblackshear/frigate": "Frigate 本地網路錄影與物件偵測架構",
    "browser-use/browser-use": "Browser Use 瀏覽器操作代理架構",
    "bytedance/deer-flow": "DeerFlow 長時程超級代理架構",
    "crewAIInc/crewAI": "CrewAI 角色扮演代理協作架構",
    "deepseek-ai/DeepSeek-R1": "DeepSeek-R1 推理強化學習架構",
    "deepspeedai/DeepSpeed": "DeepSpeed 大規模訓練與推理優化架構",
    "facebookresearch/sam3": "Meta SAM 3 可提示影像分割架構",
    "facebookresearch/segment-anything": "Segment Anything 可提示分割基礎模型架構",
    "FoundationAgents/MetaGPT": "MetaGPT 多角色軟體公司代理架構",
    "google-ai-edge/mediapipe": "MediaPipe 跨平台串流媒體機器學習架構",
    "graphdeco-inria/gaussian-splatting": "3D Gaussian Splatting 即時輻射場架構",
    "haotian-liu/LLaVA": "LLaVA 視覺指令微調架構",
    "hiyouga/LlamaFactory": "LlamaFactory 統一微調框架架構",
    "HKUDS/DeepTutor": "DeepTutor 終身個人化教學代理架構",
    "HKUDS/LightRAG": "LightRAG 輕量檢索增強生成架構",
    "HKUDS/nanobot": "Nanobot 輕量 AI 助理架構",
    "hpcaitech/ColossalAI": "ColossalAI 大模型低成本訓練架構",
    "huggingface/datasets": "Datasets 模型資料集管線架構",
    "huggingface/diffusers": "Diffusers 擴散模型生成管線架構",
    "huggingface/peft": "PEFT 參數高效微調架構",
    "huggingface/transformers": "Hugging Face Transformers 模型定義與推理框架架構",
    "huggingface/trl": "TRL 強化學習微調架構",
    "infiniflow/ragflow": "RAGFlow 代理原生檢索增強架構",
    "jina-ai/serve": "Jina AI Serve 神經搜尋服務架構",
    "junyanz/pytorch-CycleGAN-and-pix2pix": "CycleGAN 與 pix2pix 影像轉換架構",
    "langchain-ai/langchain": "LangChain 代理工程平台架構",
    "langchain-ai/langgraph": "LangGraph 狀態化代理編排架構",
    "langgenius/dify": "Dify 代理工作流與 RAG 平台架構",
    "langfuse/langfuse": "Langfuse 代理可觀測性平台架構",
    "lucidrains/vit-pytorch": "Vision Transformer PyTorch 實作架構",
    "matterport/Mask_RCNN": "Mask R-CNN 實例分割架構",
    "mem0ai/mem0": "Mem0 代理記憶層架構",
    "MemPalace/mempalace": "MemPalace 代理記憶架構",
    "microsoft/autogen": "AutoGen 多代理對話編程架構",
    "microsoft/graphrag": "GraphRAG 圖結構檢索增強架構",
    "microsoft/unilm": "UniLM 大規模自監督預訓練架構",
    "milvus-io/milvus": "Milvus 雲原生向量資料庫架構",
    "modelscope/FunASR": "FunASR 語音辨識與語音理解架構",
    "mudler/LocalAI": "LocalAI 本機多模態推論引擎架構",
    "openai/whisper": "Whisper 弱監督語音辨識架構",
    "opencv/opencv": "OpenCV 開源電腦視覺函式庫架構",
    "open-mmlab/mmdetection": "MMDetection 物件偵測工具箱架構",
    "OpenHands/OpenHands": "OpenHands AI 驅動開發代理架構",
    "open-webui/open-webui": "Open WebUI 自託管模型介面架構",
    "PaddlePaddle/PaddleOCR": "PaddleOCR 文件影像結構化架構",
    "promptfoo/promptfoo": "Promptfoo 提示評估與紅隊測試架構",
    "pytorch/pytorch": "PyTorch 張量與動態神經網路架構",
    "QwenLM/qwen-code": "Qwen Code 命令行編程代理架構",
    "rasbt/LLMs-from-scratch": "LLMs-from-scratch 模型實作教學架構",
    "ray-project/ray": "Ray 分散式 AI 運算引擎架構",
    "roboflow/supervision": "Roboflow Supervision 電腦視覺工具鏈架構",
    "rtk-ai/rtk": "RTK 編碼代理架構",
    "run-llama/llama_index": "LlamaIndex 文件處理與檢索架構",
    "scikit-learn/scikit-learn": "scikit-learn 經典機器學習管線架構",
    "screenpipe/screenpipe": "ScreenPipe 桌面螢幕與音訊擷取架構",
    "sgl-project/sglang": "SGLang 結構化語言模型服務架構",
    "Significant-Gravitas/AutoGPT": "AutoGPT 自主目標導向代理架構",
    "state-spaces/mamba": "Mamba 選擇性狀態空間模型架構",
    "SYSTRAN/faster-whisper": "Faster-Whisper 加速語音轉錄架構",
    "tensorflow/tensorflow": "TensorFlow 分散式機器學習框架架構",
    "triton-lang/triton": "Triton GPU 核心編程與效能優化架構",
    "Tencent/ncnn": "ncnn 行動端神經網路推理架構",
    "ultralytics/ultralytics": "Ultralytics YOLO 即時偵測與分割架構",
    "unclecode/crawl4ai": "Crawl4AI 代理導向爬蟲架構",
    "unslothai/unsloth": "Unsloth 高效微調核心架構",
    "VectifyAI/PageIndex": "PageIndex 文件索引與檢索架構",
    "vllm-project/vllm": "vLLM 高吞吐推理與記憶體管理架構",
    "zeroclaw-labs/zeroclaw": "ZeroClaw 自主個人助理基礎設施架構",
    "1Panel-dev/MaxKB": "MaxKB 知識庫問答平台架構",
    "AUTOMATIC1111/stable-diffusion-webui": "Stable Diffusion WebUI 生成管線架構",
    "agentscope-ai/QwenPaw": "QwenPaw 桌面代理架構",
    "BerriAI/litellm": "LiteLLM 多模型統一閘道架構",
    "chatchat-space/Langchain-Chatchat": "Langchain-Chatchat 本地知識庫問答架構",
    "CMU-Perceptual-Computing-Lab/openpose": "OpenPose 多人姿態估計架構",
    "deepset-ai/haystack": "Haystack 檢索管線架構",
    "emcie-co/parlant": "Parlant 可靠客服代理架構",
    "getzep/graphiti": "Graphiti 時序知識圖譜架構",
    "ggml-org/llama.cpp": "llama.cpp 輕量 C/C++ 推理引擎架構",
    "khoj-ai/khoj": "Khoj 個人知識搜尋代理架構",
    "labring/FastGPT": "FastGPT 知識庫與工作流平台架構",
    "mastra-ai/mastra": "Mastra TypeScript AI 代理框架架構",
    "mlflow/mlflow": "MLflow 模型生命週期平台架構",
    "NVIDIA/Megatron-LM": "Megatron-LM 超大 Transformer 訓練架構",
    "NVIDIA-NeMo/Speech": "NeMo Speech 可擴充生成式語音架構",
    "NVIDIA/TensorRT-LLM": "TensorRT-LLM 模型編譯與服務架構",
    "ollama/ollama": "Ollama 本機大模型服務架構",
    "Tencent/WeKnora": "WeKnora 知識問答平台架構",
}

DESCRIPTION_TRANSLATIONS = {
    "1Panel-dev/MaxKB": "強大易用的開源企業級智慧體平台；可用於建立企業級代理與知識庫問答。",
    "chatchat-space/Langchain-Chatchat": (
        "基於 Langchain 與 ChatGLM、Qwen、Llama 等語言模型的 RAG 與 Agent 應用；"
        "支援本機知識庫問答。"
    ),
}

CATEGORY_OVERRIDES = {
    "1Panel-dev/MaxKB": "rag",
    "AUTOMATIC1111/stable-diffusion-webui": "model_framework",
    "agentscope-ai/QwenPaw": "agent",
    "BerriAI/litellm": "llm_serving",
    "blakeblackshear/frigate": "vision",
    "bytedance/deer-flow": "agent",
    "chatchat-space/Langchain-Chatchat": "rag",
    "CMU-Perceptual-Computing-Lab/openpose": "vision",
    "crewAIInc/crewAI": "agent",
    "deepseek-ai/DeepSeek-R1": "model_framework",
    "deepspeedai/DeepSpeed": "model_framework",
    "deepset-ai/haystack": "rag",
    "emcie-co/parlant": "agent",
    "facebookresearch/sam3": "vision",
    "facebookresearch/segment-anything": "vision",
    "FoundationAgents/MetaGPT": "agent",
    "getzep/graphiti": "rag",
    "ggml-org/llama.cpp": "edge",
    "google-ai-edge/mediapipe": "vision",
    "graphdeco-inria/gaussian-splatting": "vision",
    "haotian-liu/LLaVA": "vision",
    "hiyouga/LlamaFactory": "model_framework",
    "HKUDS/DeepTutor": "agent",
    "HKUDS/LightRAG": "rag",
    "HKUDS/nanobot": "agent",
    "hpcaitech/ColossalAI": "model_framework",
    "huggingface/datasets": "model_framework",
    "huggingface/diffusers": "model_framework",
    "huggingface/peft": "model_framework",
    "huggingface/transformers": "model_framework",
    "huggingface/trl": "model_framework",
    "infiniflow/ragflow": "rag",
    "jina-ai/serve": "rag",
    "junyanz/pytorch-CycleGAN-and-pix2pix": "vision",
    "khoj-ai/khoj": "rag",
    "labring/FastGPT": "rag",
    "langchain-ai/langchain": "agent",
    "langchain-ai/langgraph": "agent",
    "langgenius/dify": "agent",
    "langfuse/langfuse": "mlops",
    "lucidrains/vit-pytorch": "vision",
    "matterport/Mask_RCNN": "vision",
    "mem0ai/mem0": "rag",
    "MemPalace/mempalace": "rag",
    "microsoft/autogen": "agent",
    "microsoft/graphrag": "rag",
    "microsoft/unilm": "model_framework",
    "milvus-io/milvus": "rag",
    "modelscope/FunASR": "speech",
    "mlflow/mlflow": "mlops",
    "mastra-ai/mastra": "agent",
    "mudler/LocalAI": "edge",
    "NVIDIA/Megatron-LM": "model_framework",
    "NVIDIA-NeMo/Speech": "speech",
    "NVIDIA/TensorRT-LLM": "llm_serving",
    "ollama/ollama": "edge",
    "openai/whisper": "speech",
    "browser-use/browser-use": "agent",
    "opencv/opencv": "vision",
    "open-mmlab/mmdetection": "vision",
    "OpenHands/OpenHands": "agent",
    "open-webui/open-webui": "llm_serving",
    "PaddlePaddle/PaddleOCR": "vision",
    "promptfoo/promptfoo": "mlops",
    "pytorch/pytorch": "model_framework",
    "QwenLM/qwen-code": "agent",
    "rasbt/LLMs-from-scratch": "model_framework",
    "ray-project/ray": "general_ml",
    "roboflow/supervision": "vision",
    "rtk-ai/rtk": "agent",
    "run-llama/llama_index": "rag",
    "scikit-learn/scikit-learn": "general_ml",
    "screenpipe/screenpipe": "vision",
    "sgl-project/sglang": "llm_serving",
    "Significant-Gravitas/AutoGPT": "agent",
    "state-spaces/mamba": "model_framework",
    "SYSTRAN/faster-whisper": "speech",
    "tensorflow/tensorflow": "model_framework",
    "triton-lang/triton": "model_framework",
    "Tencent/ncnn": "edge",
    "Tencent/WeKnora": "rag",
    "ultralytics/ultralytics": "vision",
    "unclecode/crawl4ai": "rag",
    "unslothai/unsloth": "model_framework",
    "VectifyAI/PageIndex": "rag",
    "vllm-project/vllm": "llm_serving",
    "zeroclaw-labs/zeroclaw": "agent",
}

CATEGORY_LABELS = {
    "vision": "電腦視覺",
    "llm_serving": "大模型推理服務",
    "model_framework": "模型框架",
    "agent": "自主代理",
    "rag": "檢索增強",
    "speech": "語音處理",
    "robotics": "機器人模擬",
    "edge": "端側推理",
    "mlops": "模型維運",
    "general_ml": "通用機器學習",
    "general": "AI 系統",
}

LAYER_TITLES = (
    "輸入與感知層",
    "模型推理層",
    "工具與代理協作層",
    "記憶與資料層",
    "輸出與監控層",
)

LAYERS: dict[str, list[str]] = {
    "vision": [
        "接收影像、影片幀、文件或感測器畫面，先完成縮放、正規化、色彩空間轉換與時間戳對齊；若專案支援文字提示，則同時接收文字提示。",
        "以預訓練視覺主幹提取特徵，再由偵測頭、分割頭或追蹤模組輸出候選框、遮罩、關鍵點與概念比對結果。",
        "把推論結果包成可程式化 API，並與標註工具、規則引擎、影像管線或下游代理串接。",
        "保存模型權重、類別標籤、註解檔、特徵索引與推論快取；影像與向量索引分離，方便版本比對。",
        "輸出結構化 predictions 與信心分數，並監控準確率、延遲、輸入漂移與邊緣案例；高風險用途保留人工覆核。",
    ],
    "llm_serving": [
        "接收提示詞、多輪對話與工具結果，執行分詞、序列拼接、前綴快取比對與批次排程。",
        "把模型切分為注意力、前饋與取樣階段，配合 KV cache、分頁記憶體、量化或 CUDA graph 降低延遲。",
        "透過 OpenAI 相容介面、function calling 或路由層連接代理、工具與外部服務。",
        "管理模型權重、tokenizer、分頁快取、請求佇列與工作階段狀態，並以設定檔記錄模型版本。",
        "串流回傳 token，記錄 TTFT、吞吐、GPU 占用與錯誤率，並以熔斷與重試處理超載。",
    ],
    "model_framework": [
        "接收張量、資料集或文字序列，透過 transform、tokenizer 與 collate 統一訓練及推論格式。",
        "以模組化神經網路層組合注意力、卷積或狀態空間塊，向前傳播與自動微分由框架核心負責。",
        "提供 trainer、checkpoint、optimizer、分散式策略與第三方工具整合，讓研究與部署共用模型定義。",
        "保存權重、最佳化器狀態、資料快取與實驗中介結果；版本化 checkpoint 是重現實驗的關鍵。",
        "輸出 logits、生成結果與訓練指標，並以評估迴圈、警告與測試案例追蹤退化。",
    ],
    "agent": [
        "接收任務目標、對話歷史、文件與工具描述，轉成代理可消費的 context。",
        "由大型語言模型拆解意圖、生成計畫與選擇工具，並以反思或驗證步驟修正輸出。",
        "以工具登錄表串接搜尋、程式執行、瀏覽器或企業 API；多代理角色分工與交接協定形成工作流程。",
        "區分短期對話記憶、長期向量記憶與逐步累積的技能／規則檔，並保存 traces 供回溯。",
        "輸出結構化動作與最終答案，搭配權限確認、人工核准、成本預算與軌跡稽核降低自主風險。",
    ],
    "rag": [
        "擷取 PDF、網頁、程式碼庫或文件，進行切塊、清洗與中繼資料抽取。",
        "以嵌入向量或圖結構建立索引，查詢時做向量與關鍵字混合檢索、重排序，再交由語言模型生成答案。",
        "把檢索、rerank、引用與工具呼叫包成可組合工作流，供代理在任務中反覆取用。",
        "保存向量索引、圖關係、文件版本與 chunk provenance；增量更新避免全文重建。",
        "回傳答案與引用來源，並監控召回率、幻覺率與索引新鮮度；無命中時需明確降級。",
    ],
    "speech": [
        "接收音訊波形或串流音訊，做取樣率統一、VAD 切段與聲學特徵擷取。",
        "以卷積或 Transformer 編碼器把聲學特徵映射為文字機率，再經解碼器與語言模型修正。",
        "提供 CLI、Python API 或服務端點，能與字幕、翻譯、檢索與代理流程串接。",
        "保存聲學模型、語言模型、詞表與語言適應資料；長音訊以片段與時間戳保存。",
        "輸出轉錄文字、時間戳與信心分數，並監控 WER、延遲與幻覺；敏感音訊需去識別化。",
    ],
    "robotics": [
        "接收模擬或實機感測資料與任務指令，並對齊座標系與時間步。",
        "以策略網路或強化學習產生動作分布，配合世界模型預測下一步狀態。",
        "透過模擬執行器、環境 API 與控制器銜接，讓訓練、評估與部署共用介面。",
        "保存 rollout、獎勵、示範軌跡與 checkpoint，供離線學習與回歸測試。",
        "輸出動作指令與成功率指標，並以碰撞、越界與安全停止規則監控。",
    ],
    "edge": [
        "接收本機文字、影像或語音輸入，完成分詞或預處理與資源檢查。",
        "以量化、算子融合與記憶體規劃在 CPU、GPU 或加速器上執行，降低依賴與延遲。",
        "提供本機 API 或 CLI，能離線串接代理、RAG 與桌面應用。",
        "保存模型檔、快取與離線索引；資料預設留在裝置端。",
        "輸出生成結果與資源用量，並監控記憶體、溫度與降級策略。",
    ],
    "mlops": [
        "接收資料版本、模型設定、提示模板與評估案例。",
        "以實驗與評估管線比較不同模型或提示，並把結果轉為可比較指標。",
        "串接 CI、模型註冊中心、代理閘道與告警系統，形成可重複的交付流程。",
        "保存 run、artifact、提示版本與註解，確保結果可回溯。",
        "輸出報表、通過或失敗判定與風險告警，並以回填測試防止回歸。",
    ],
    "general_ml": [
        "接收數值、類別或文字特徵，進行清洗、切分與特徵工程標準化流程。",
        "由傳統估計器或神經模型擬合資料，並以交叉驗證選擇參數。",
        "以 pipeline 串接前處理、模型與後處理，方便打包成服務或代理工具。",
        "保存特徵定義、模型參數與訓練中繼資料，避免資料洩漏。",
        "輸出預測與評估指標，並監控資料漂移與模型退化。",
    ],
    "general": [
        "接收任務資料與設定，依專案公開介面完成必要前處理。",
        "以 README 所述核心模組進行推論，實際演算法細節以原始碼為準。",
        "透過公開 API 或 CLI 與外部系統串接。",
        "保存模型、設定與執行結果，支援重現與版本比對。",
        "輸出結構化結果並追蹤錯誤與資源使用情形。",
    ],
}

EVIDENCE_HINTS: dict[str, list[tuple[str, str]]] = {
    "vision": [
        (r"promptable|text prompt|visual prompt", "可提示分割（promptable segmentation）"),
        (r"segmentation|segment", "分割模型（segmentation）"),
        (r"detection|object detect|yolo", "物件偵測（object detection）"),
        (r"tracking", "物件追蹤（tracking）"),
        (r"open.vocabulary|concept", "開放詞彙概念（open vocabulary）"),
        (r"image processing|opencv", "影像處理（image processing）"),
        (r"ocr|document", "文件辨識（OCR）"),
        (r"pose|keypoint", "姿態與關鍵點（pose estimation）"),
    ],
    "llm_serving": [
        (r"pagedattention|paged attention", "分頁注意力（PagedAttention）"),
        (r"continuous batching|chunked prefill|prefix cach", "連續批次與前綴快取"),
        (r"kv cache|key and value memory", "KV cache 記憶體管理"),
        (r"quantization|fp8|int4|gguf", "量化權重（quantization）"),
        (r"openai.compatible|openai api", "OpenAI 相容介面"),
        (r"distributed|tensor parallel|multi.gpu", "分散式與張量平行"),
        (r"cuda graph|attention kernel", "CUDA graph 與注意力核心"),
    ],
    "model_framework": [
        (r"pretrained|pre.trained|model hub", "預訓練模型與模型中心"),
        (r"pipeline", "Pipeline 高階介面"),
        (r"pytorch|torch", "PyTorch 運算骨幹"),
        (r"transformer|attention", "Transformer 注意力"),
        (r"state space|ssm|selective scan", "狀態空間模型與選擇性掃描"),
        (r"fine.tun|finetun|lora|peft", "微調與參數高效調整"),
        (r"reinforcement learning|rl", "強化學習"),
        (r"quantization|4.bit|8.bit", "低精度量化"),
        (r"distributed|deepspeed|colossal", "分散式訓練"),
    ],
    "agent": [
        (r"multi.agent|multi agent", "多代理協作"),
        (r"tool|function call", "工具呼叫（tool calling）"),
        (r"browser|web", "瀏覽器與網路操作"),
        (r"memory|long.term", "記憶模組"),
        (r"workflow|graph|state", "狀態化工作流"),
        (r"code|cli|terminal", "程式與命令列介面"),
        (r"rag|retriev", "檢索增強"),
        (r"self.host|local", "自託管與本機部署"),
    ],
    "rag": [
        (r"retrieval|retriev", "檢索模組"),
        (r"vector|embedding", "向量與嵌入"),
        (r"knowledge graph|graphrag", "知識圖譜"),
        (r"chunk|ingest|document", "文件切塊與攝入"),
        (r"rerank|re.rank", "重排序"),
        (r"citation|source", "引用與來源追蹤"),
        (r"self.host|local", "本機與自託管"),
    ],
    "speech": [
        (r"whisper|speech recognition|asr", "語音辨識"),
        (r"transcription|transcript", "轉錄管線"),
        (r"streaming|real.time", "串流與即時處理"),
        (r"subtitle|caption", "字幕產生"),
        (r"diarization|speaker", "說話人分離"),
        (r"language|multilingual", "多語言支援"),
    ],
    "robotics": [
        (r"simulation|simulator", "模擬環境"),
        (r"reinforcement learning|rl", "強化學習"),
        (r"robot|drone|airsim", "機器人與無人載具"),
        (r"policy|action", "策略與動作輸出"),
        (r"sensor|lidar|camera", "感測器輸入"),
    ],
    "edge": [
        (r"quantization|gguf|int4|int8", "量化模型"),
        (r"local|offline|self.host", "本機離線部署"),
        (r"cpu|arm|mobile|edge", "CPU 與行動端最佳化"),
        (r"llama.cpp|cuda|metal|vulkan", "加速器後端"),
        (r"openai.api|api server", "本機 API 服務"),
    ],
    "mlops": [
        (r"tracking|experiment", "實驗追蹤"),
        (r"evaluation|eval|benchmark", "評估與基準測試"),
        (r"observability|trace|monitor", "可觀測性與軌跡"),
        (r"registry|artifact", "模型註冊與產出物"),
        (r"ci|pipeline", "自動化管線"),
        (r"prompt|agent", "提示與代理治理"),
    ],
    "general_ml": [
        (r"estimator|pipeline", "估計器與管線"),
        (r"cross.validation|train.test", "交叉驗證"),
        (r"dataset|data", "資料集處理"),
        (r"feature|preprocess", "特徵與前處理"),
        (r"distributed|ray", "分散式運算"),
    ],
    "general": [
        (r"framework|library|platform", "框架與平台"),
        (r"api|cli", "API 與命令列介面"),
        (r"model|inference", "模型與推論"),
        (r"local|self.host", "本機與自託管"),
    ],
}

APPLICATIONS: dict[str, dict[str, list[str]]] = {
    "vision": {
        "maritime": [
            "情境一：SAR 船舶目標偵測。輸入衛星影像與 AIS 位置；系統以 {repo} 的視覺管線產生候選框與分類，再與 AIS 比對降低誤報。價值是擴大海域監測覆蓋；風險是陰影與波浪造成假陽性。",
            "情境二：港口攝影機船舶軌跡追蹤。輸入碼頭影像序列；把偵測結果串接追蹤模組，輸出航向與停靠事件供調度員覆核。風險是夜間與雨霧造成漏偵。",
        ],
        "medical": [
            "情境一：病理切片病灶分割。輸入全場切片影像；模型輸出細胞或組織遮罩，由醫師標註。需臨床驗證，不能直接作為診斷。",
            "情境二：胸部 X 光異常篩檢。輸入影像；系統標出可疑區域與信心分數，作為放射科閱片順序輔助。資料脫敏與偏差檢查不可省略。",
        ],
        "general": [
            "情境一：零售貨架商品辨識。輸入貨架照片；模型輸出品項與數量，用於補貨提醒。光照與包材變化會影響穩定度。",
            "情境二：自駕場景語意分割。輸入行車影像；輸出車道、行人與障礙物遮罩，供路徑規劃使用。需冗餘感測與安全備援。",
        ],
    },
    "llm_serving": {
        "maritime": [
            "情境一：航行日誌問答。輸入航行日誌、氣象與 AIS 摘要；以 {repo} 的服務層批次處理查詢並回傳引用段落，協助事故覆查。需避免編造事件。",
            "情境二：港口調度代理。輸入泊位、船舶與工班資訊；代理反覆呼叫推理服務產生調度草案，最終由人類核准。尖峰時段需排程與限流。",
        ],
        "medical": [
            "情境一：病歷摘要。輸入出院病歷與檢驗報告；模型產生結構化摘要供醫師核對。屬高風險應用，需保留原文對照。",
            "情境二：臨床決策支援。輸入指引與病人資料；服務提供候選建議與依據，不直接下醫囑。延遲與幻覺都要監控。",
        ],
        "general": [
            "情境一：客服助理。輸入知識庫與對話；推理服務串流回覆並呼叫訂單工具。需過濾幻覺與個資外洩。",
            "情境二：程式碼生成。輸入需求與儲存庫脈絡；模型輸出修補建議與測試。應在隔離環境執行並人工審查。",
        ],
    },
    "model_framework": {
        "maritime": [
            "情境一：船舶軌跡預測模型。輸入 AIS 時序；以 {repo} 的模型定義建立中間層並訓練，輸出未來航跡分布。需處理訊號缺席與雜訊。",
            "情境二：港口壅塞分類。輸入作業與氣象特徵；用同一模型定義訓練與部署版本，便於回滾。標註成本是瓶頸。",
        ],
        "medical": [
            "情境一：影像分類模型研究。輸入標註影像；框架負責資料管線與訓練迴圈，研究人員專注模型設計。結果需外部驗證。",
            "情境二：臨床文字模型微調。輸入去識別病歷；以預訓練模型微調並保存 checkpoint。法規與偏差評估不可少。",
        ],
        "general": [
            "情境一：推薦模型原型。輸入使用者行為；快速比較多種模型架構。離線指標與線上行為可能不一致。",
            "情境二：異常偵測模型訓練與部署。輸入感測時序；把同一模型定義輸出成服務。需監控輸入漂移。",
        ],
    },
    "agent": {
        "maritime": [
            "情境一：港口異常通報代理。輸入感測告警與規章；代理檢索規則、比對事件並草擬通報，最後由值班人員核准。工具權限需最小化。",
            "情境二：船隊維護助理。輸入保修紀錄與零件手冊；代理拆解檢查步驟並呼叫查詢工具。錯誤動作可能造成維修風險。",
        ],
        "medical": [
            "情境一：病人衛教代理。輸入病歷與衛教指引；代理產生個人化說明並引用來源。需避免提供未核准建議。",
            "情境二：臨床流程助理。輸入檢查排程與指引；代理協調工具與提醒，醫師保留最終決定權。軌跡需保存稽核。",
        ],
        "general": [
            "情境一：研究與程式代理。輸入問題與儲存庫；代理搜尋、執行程式並回傳變更。需沙箱與核准閘。",
            "情境二：企業流程助理。輸入文件格式與內部 API；代理自動填寫與查詢。成本與權限控管是上線前提。",
        ],
    },
    "rag": {
        "maritime": [
            "情境一：避碰規則問答。輸入避碰規則與事故案例；檢索增強回傳條文依據，供航行員查閱。版本與引用必須可追溯到官方文件。",
            "情境二：船舶維修知識查找。輸入手冊與工單；系統找出相似案例與零件型號。圖關係有助跨文件推理。",
        ],
        "medical": [
            "情境一：臨床指引檢索。輸入指引與病人摘要；系統回傳段落與引用，醫師據此判斷。不得取代臨床判斷。",
            "情境二：用藥資訊查詢。輸入藥典與病歷；檢索結果需過濾過期版本。幻覺與錯引是主要風險。",
        ],
        "general": [
            "情境一：企業知識助理。輸入手冊與工單；回答附原始段落與出處。索引更新不及時會給出過期答案。",
            "情境二：程式碼庫問答。輸入原始碼與文件；向量或圖索引協助定位模組。權限控管避免洩漏私有程式碼。",
        ],
    },
    "speech": {
        "maritime": [
            "情境一：航行記錄器語音轉錄。輸入航行錄音；系統產出時間戳文字供事故調查。方言與噪音影響辨識率，需人工校正。",
            "情境二：岸台通話摘要。輸入 VHF 錄音；轉錄後交代理提取事件。敏感通訊需授權與保存政策。",
        ],
        "medical": [
            "情境一：門診語音病歷。輸入醫病對話；系統產生草稿由醫師確認。不得未經核准直接寫入病歷。",
            "情境二：遠距照護紀錄。輸入居家訪談音訊；產出結構化摘要。個資與雜音是主要約束。",
        ],
        "general": [
            "情境一：多語字幕產生。輸入影片音訊；輸出字幕與時間軸。專有名詞需後製校正。",
            "情境二：客服通話質檢。輸入通話錄音；轉錄後做關鍵字與情緒分析。需告知當事人並遵循法規。",
        ],
    },
    "robotics": {
        "maritime": [
            "情境一：無人艇編隊模擬。輸入海況與任務；在模擬環境訓練策略再轉移實船。模擬與現實差距需校準。",
            "情境二：水下檢測機器人。輸入聲納與影像；策略控制近距離巡檢。通訊延遲限制即時決策。",
        ],
        "medical": [
            "情境一：手術機器人策略訓練。輸入解剖模型與任務；模擬中學習動作，臨床前必須大量驗證。",
            "情境二：復健輔助機器人。輸入病患動作；策略輸出助力。安全上限與急停不可省略。",
        ],
        "general": [
            "情境一：倉儲機械臂揀貨。輸入物體位姿；策略輸出抓取動作。失敗案例需回饋再訓練。",
            "情境二：自主移動載具。輸入環境地圖；模擬訓練避障後部署。實體安全層獨立於模型。",
        ],
    },
    "edge": {
        "maritime": [
            "情境一：船端離線問答。輸入本機手冊與感測摘要；模型在邊緣設備回答，避免依賴衛星鏈路。模型更新需版本管理。",
            "情境二：可攜式異常偵測。輸入影像與聲音；本機推論標記異常再回傳精簡結果。能耗與散熱是限制。",
        ],
        "medical": [
            "情境一：診間本機摘要。輸入去識別對話；本機產生草稿降低資料外傳。仍須醫師確認。",
            "情境二：遠距裝置輔助。輸入感測資料；本機模型提示異常。不可作為唯一診斷依據。",
        ],
        "general": [
            "情境一：離線文件助理。輸入本機文件；本機推論回答問題。索引更新需人工觸發。",
            "情境二：桌機自動化。輸入使用者指令；模型與本機工具協作。權限提示不可跳過。",
        ],
    },
    "mlops": {
        "maritime": [
            "情境一：船舶偵測模型追蹤。輸入訓練實驗與評估結果；平台記錄版本與指標，便於稽核。海上資料分布偏移需持續監控。",
            "情境二：港口代理上線把關。輸入提示與工具設定；評估流程比對回覆品質與成本。未通過不得部署。",
        ],
        "medical": [
            "情境一：臨床模型生命週期。輸入訓練紀錄與驗證結果；保存完整產出物供查核。法規要求可追溯。",
            "情境二：代理輸出品質測試。輸入案例集；紅隊測試找出幻覺與越權。結果需人工覆核。",
        ],
        "general": [
            "情境一：模型持續整合。輸入程式與資料版本；自動訓練與比較指標。門檻由業務定義。",
            "情境二：代理可觀測性。輸入軌跡與成本；平台告警異常與退化。隱私資料需遮罩。",
        ],
    },
    "general_ml": {
        "maritime": [
            "情境一：燃油消耗預測。輸入航速、載重與海況；經典模型提供基線與可解釋特徵。極端海況外推需謹慎。",
            "情境二：港口作業時間分類。輸入裝卸紀錄；模型找出影響因子。結果供流程改善而非自動決策。",
        ],
        "medical": [
            "情境一：風險分級基線。輸入結構化病歷；模型提供可解釋特徵。臨床使用需前瞻驗證。",
            "情境二：研究資料探索。輸入公開資料集；管線協助統計分析。不得推導個人診斷。",
        ],
        "general": [
            "情境一：需求預測。輸入歷史銷售；基線模型快速驗證假設。季節性需單獨處理。",
            "情境二：異常分數建模。輸入感測統計特徵；傳統模型提供穩定基線。與深度模型互補。",
        ],
    },
    "general": {
        "maritime": [
            "情境一：航行資料結構化。輸入 AIS 與氣象；系統產出可供分析的事件表。需驗證時間同步。",
            "情境二：港口文件分類。輸入單據掃描；系統依專案處理流程分級。人工覆核不可省略。",
        ],
        "medical": [
            "情境一：病歷文件整理。輸入去識別文本；系統輸出結構化欄位。需遵循保密規範。",
            "情境二：研究資料前處理。輸入公開資料集；管線標準化格式。結果僅供研究。",
        ],
        "general": [
            "情境一：文件自動化。輸入表單與附件；系統提取欄位並產生摘要。格式變化需調適。",
            "情境二：內部搜尋助理。輸入文件集合；系統回傳相關段落。權限與引用需落實。",
        ],
    },
}

LIMITATIONS: dict[str, list[str]] = {
    "vision": [
        "模型對光線、遮蔽與領域偏移敏感，跨海域或醫院資料需重新驗證。",
        "標註品質與類別不平衡會直接影響邊界案例表現。",
        "分割與偵測結果仍需人工覆核才能作為決策依據。",
        "README 未完整揭露的模組細節以公開描述推導，實際行為應以原始碼為準。",
    ],
    "llm_serving": [
        "推理延遲與成本受模型大小、批次與硬體影響，需實測而非依估計。",
        "快取與排程策略在高並行下可能產生公平性與飢餓問題。",
        "輸出幻覺與工具誤用需靠治理層攔截，框架本身不保證正確性。",
        "README 未揭露的優化細節以公開描述推導，部署前應查閱原始碼。",
    ],
    "model_framework": [
        "框架提供積木，不保證模型設計正確；資料洩漏與評估偏差仍須自行檢查。",
        "分散式訓練對網路與記憶體敏感，失敗重試與檢查點策略需預先規劃。",
        "不同硬體與版本可能產生數值差異，實驗需固定種子與環境。",
        "README 未揭露的模組邊界以公開描述推導，實際應用程式介面以原始碼為準。",
    ],
    "agent": [
        "自主代理可能誤用工具或累積錯誤記憶，需最小權限與人工核准。",
        "多代理協作增加除錯難度，完整軌跡是可維運性的前提。",
        "成本與延遲隨工具呼叫增加而上升，需預算與熔斷。",
        "README 未揭露的內部策略以公開描述推導，實際流程應查原始碼。",
    ],
    "rag": [
        "索引新鮮度與切塊策略直接影響召回，文件更新需版本化。",
        "向量相似度不等於語意正確，仍可能檢索到相似但錯誤的段落。",
        "引用與權限控管需同時落實，避免敏感文件外洩。",
        "README 未揭露的索引細節以公開描述推導，調參需實測。",
    ],
    "speech": [
        "噪音、口音與重疊說話會明顯降低辨識率。",
        "長音訊切段可能造成上下文斷裂與時間戳漂移。",
        "轉錄結果可能出現幻覺文字，正式用途需人工校對。",
        "README 未揭露的訓練細節以公開描述推導，實際效能依模型為準。",
    ],
    "robotics": [
        "模擬與現實差距是部署的主要風險。",
        "安全停止與獨立控制器不可依賴模型本身。",
        "獎勵設計不當會產生非預期行為，需大量場景測試。",
        "README 未揭露的環境細節以公開描述推導，實機驗證不可省略。",
    ],
    "edge": [
        "邊緣算力與記憶體限制會影響模型選擇與量化精度。",
        "離線模型更新與版本回滾需要額外治理流程。",
        "資料留在裝置降低外傳風險，但裝置遺失仍需加密與清除機制。",
        "README 未揭露的硬體支援以公開描述推導，實際相容性需實測。",
    ],
    "mlops": [
        "指標化不等於品質保證，仍需領域專家判讀。",
        "追蹤資料本身可能含敏感資訊，需遮罩與存取控管。",
        "自動化門檻設定不當會造成誤報或漏報。",
        "README 未揭露的整合細節以公開描述推導，實際流程以原始碼為準。",
    ],
    "general_ml": [
        "基線模型對非線性與高維資料能力有限，需與深度方法比較。",
        "特徵工程可能引入人為偏差，應做公平性檢查。",
        "資料漂移會使線下表現無法延伸到線上。",
        "README 未揭露的實驗設定以公開描述推導，實際參數需查原始碼。",
    ],
    "general": [
        "公開描述不足以確認所有模組邊界，本文以 README 與 topics 做保守推導。",
        "部署前需自行驗證效能、安全與法規要求。",
        "外部依賴版本變動可能造成行為差異。",
        "任何高風險場景都應保留人工覆核與回滾機制。",
    ],
}

SIMPLIFIED_ONLY = set(
    "们个这来时会说对开关进过还从让数据结扩监转换维学习仅为实际产输请队状态"
    "记录设执调预测边风险隐资讯处图谱忆优显动变质验证该识别导标参数误归"
    "后纳续与将库业务简体单门车马鸟鱼龙凤问间闻开启丝专严丽举么义乌乐乔乡书"
    "买乱争亏云亩亲众伞伟传伤伦伪佣侦侧仑仓仪艺兰兴养兽冈写军农冯冲决净减凑"
    "凛凭凯击凿办劝励势勋医汇区协卢卤卫厂厉压厌厅历参双发叶号叹叽吁吓吗呗员"
    "呛呜哒哔嗦嗫噜嗳嘱嚣园围"
)
URL_RE = re.compile(r"https?://[^\s)）]+")
LINK_LABEL_RE = re.compile(r"\]\(https?://[^)]+\)")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+")


def load_registry() -> dict[str, dict[str, Any]]:
    if not REGISTRY_PATH.exists():
        return {}
    data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    return {str(k): v for k, v in data.items()}


def classify(meta: dict[str, Any]) -> str:
    full_name = str(meta.get("full_name") or "")
    if full_name in CATEGORY_OVERRIDES:
        return CATEGORY_OVERRIDES[full_name]
    identity = " ".join((
        str(meta.get("full_name") or ""),
        str(meta.get("description") or ""),
        " ".join(str(t) for t in (meta.get("topics") or [])),
    )).casefold()
    rules = (
        ("speech", ("whisper", "speech", "asr", "funasr", "tts", "transcription")),
        ("vision", ("sam", "segment", "detection", "yolo", "opencv", "ocr", "openpose",
                    "mask", "gaussian", "cyclegan", "llava", "vision", "frigate",
                    "screenpipe", "paddleocr")),
        ("rag", ("rag", "llama_index", "graphiti", "mem0", "mempalace", "khoj",
                 "pageindex", "chatchat", "weknora", "fastgpt", "docsgpt", "maxkb",
                 "haystack", "crawl4ai")),
        ("agent", ("agent", "autogpt", "langchain", "langgraph", "autogen", "crewai",
                   "metagpt", "browser-use", "openhands", "deer-flow", "nanobot", "qwenpaw",
                   "qwen-code", "rtk", "windmill", "parlant", "zeroclaw", "mastra", "dify")),
        ("edge", ("llama.cpp", "ollama", "localai", "ncnn", "tensorrt", "open-webui")),
        ("llm_serving", ("vllm", "sglang", "litellm", "flashinfer", "inference", "serving")),
        ("robotics", ("genesis", "airsim", "unity", "ml-agents", "robot")),
        ("mlops", ("mlflow", "langfuse", "promptfoo", "observability")),
        ("general_ml", ("scikit-learn", "datasets", "ray")),
        ("model_framework", ("transformers", "pytorch", "tensorflow", "diffusers", "peft",
                             "trl", "accelerate", "deepspeed", "colossalai", "megatron",
                             "unilm", "mediapipe", "mamba", "deepseek-r1", "llamafactory",
                             "unsloth", "llms-from-scratch", "stable-diffusion")),
    )
    for category, keys in rules:
        if any(key in identity for key in keys):
            return category
    readme = str(meta.get("readme_excerpt") or "")[:4000].casefold()
    for category, keys in rules:
        if any(key in readme for key in keys):
            return category
    return "general"


def display_name(meta: dict[str, Any]) -> str:
    full_name = str(meta.get("full_name") or "")
    if full_name in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[full_name]
    slug = full_name.rsplit("/", 1)[-1]
    return f"{slug} {CATEGORY_LABELS[classify(meta)]}架構"


def _compact(text: object, limit: int = 220) -> str:
    value = " ".join(str(text or "").replace("\n", " ").split()).strip()
    value = LINK_LABEL_RE.sub("]", value)
    value = URL_RE.sub("", value)
    value = re.sub(r"\s+", " ", value).strip()
    if len(value) <= limit:
        return value
    return value[: limit - 1].rstrip() + "…"


def _description(meta: dict[str, Any]) -> str:
    full_name = str(meta.get("full_name") or "")
    if full_name in DESCRIPTION_TRANSLATIONS:
        return DESCRIPTION_TRANSLATIONS[full_name]
    text = _compact(meta.get("description"), 240)
    if text:
        return text
    sections = meta.get("sections") or {}
    return _compact(sections.get("what"), 240) or "公開描述未提供"


def _evidence_items(meta: dict[str, Any], category: str) -> list[str]:
    sections = meta.get("sections") or {}
    blob = "\n".join(str(x or "") for x in (
        meta.get("description"),
        meta.get("readme_excerpt"),
        sections.get("what"),
        sections.get("tech"),
        sections.get("architecture"),
    )).casefold()
    found: list[str] = []
    for pattern, label in EVIDENCE_HINTS[category]:
        if re.search(pattern, blob, re.IGNORECASE) and label not in found:
            found.append(label)
        if len(found) >= 5:
            break
    return found or ["README 未提供可明確抽取的模組關鍵字"]


def _evidence_text(meta: dict[str, Any], category: str) -> str:
    return "、".join(_evidence_items(meta, category))


def _readme_quotes(meta: dict[str, Any], category: str) -> list[str]:
    sections = meta.get("sections") or {}
    source = str(meta.get("readme_excerpt") or "")
    if not source:
        source = "\n".join(str(sections.get(k) or "") for k in ("what", "tech", "architecture"))
    keywords = "|".join(p for p, _ in EVIDENCE_HINTS[category][:6])
    pattern = re.compile(keywords, re.IGNORECASE) if keywords else None
    quotes: list[str] = []
    for raw in source.splitlines():
        line = raw.strip()
        if not line or HEADING_RE.match(line):
            continue
        if BULLET_RE.match(line):
            line = BULLET_RE.sub("", line)
        if pattern and not pattern.search(line):
            continue
        clean = _compact(line, 130)
        if len(clean) < 24 or clean in quotes:
            continue
        if any(char in SIMPLIFIED_ONLY for char in clean):
            continue
        quotes.append(clean)
        if len(quotes) >= 3:
            break
    return quotes


def _paper_urls(meta: dict[str, Any]) -> list[str]:
    urls: list[str] = []
    for value in meta.get("paper_urls") or []:
        url = str(value).strip()
        if not url.startswith(("https://arxiv.org/", "https://doi.org/")):
            continue
        if url not in urls:
            urls.append(url)
    return urls


def build_tech(day: str, meta: dict[str, Any]) -> dict[str, Any]:
    """依 registry metadata 產生通過 model schema 的技術拆解資料。"""
    category = classify(meta)
    full_name = str(meta.get("full_name") or "")
    repo_url = str(meta.get("html_url") or "")
    stars = int(meta.get("stars") or 0)
    evidence_items = _evidence_items(meta, category)
    evidence = "、".join(evidence_items)
    papers = _paper_urls(meta)

    grounding = (
        f"錨點專案為 {full_name}（{stars} stars，主要語言：{meta.get('language') or '未標註'}）。"
        f"依 GitHub API 描述、topics 與 README 可抽取的技術線索為：{evidence}。"
    )
    if papers:
        grounding += " README 所附方法論文已列於參考來源，作為演算法依據的補充。"

    layers: list[str] = []
    for i, (title, body) in enumerate(zip(LAYER_TITLES, LAYERS[category]), 1):
        anchor = evidence_items[(i - 1) % len(evidence_items)]
        extra = f"本層在 {full_name} 的對應線索為「{anchor}」。"
        layers.append(f"【{i}. {title}】{body}{extra}")

    principle = (
        f"本文只以 {full_name} 為實作錨點。{grounding}\n\n"
        + "\n".join(layers)
        + "\n\n五層拆分是依公開描述、topics 與 README 推導；未出現在公開資料的細節不視為已證實事實。"
    )

    caveat = (
        f"以下情境是以 {full_name} 的公開能力（技術線索：{evidence}）進行的跨域移用示例，"
        "不是專案官方宣稱的海事或醫療用途；實際部署需另行驗證資料、法規與安全要求。"
    )

    def scenario(text: str) -> str:
        rendered = text.format(repo=full_name)
        if full_name in rendered:
            return rendered
        return f"以 {full_name} 的技術線索（{evidence}）移用：{rendered}"

    maritime = caveat + "\n" + "\n".join(
        scenario(x) for x in APPLICATIONS[category]["maritime"]
    )
    medical = caveat + "\n" + "\n".join(
        scenario(x) for x in APPLICATIONS[category]["medical"]
    )
    general = caveat + "\n" + "\n".join(
        scenario(x) for x in APPLICATIONS[category]["general"]
    )
    limitations = "\n".join(f"{i}. {x}" for i, x in enumerate(LIMITATIONS[category], 1))

    rationale = (
        f"{display_name(meta)} 以 {full_name}（{stars} stars）為主軸。"
        "挑選邏輯是「最新日期配對更具代表性且星數較高的真實 AI 專案」；"
        "架構線索僅取自該專案 GitHub API 描述、topics、README 與方法論文，"
        "每日原有的五個 GitHub 專案清單維持不變。"
    )

    refs = [u for u in [repo_url, *papers] if u.startswith("http")]
    return {
        "name": display_name(meta),
        "rationale": rationale,
        "principle": principle,
        "applications_maritime": maritime,
        "applications_medical": medical,
        "applications_general": general,
        "limitations": limitations,
        "reference_urls": list(dict.fromkeys(refs)),
        "related_repos": [repo_url],
    }
