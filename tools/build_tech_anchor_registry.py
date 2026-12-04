"""建立每日 AI 技術拆解的「真實 repo 主軸」對照表。

以 GitHub API 取得高 star AI 專案與 README，產出 tools/data/tech_anchor_registry.json。
日期越新配對星數越高／越具代表性的專案；既有每日 5 repo 清單不變。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from collectors.repo_parse import build_repo_sections, clean_readme, extract_paper_urls  # noqa: E402
from collectors.repo_sources import RepoSources  # noqa: E402
from tools.global_dedupe_repair import all_days  # noqa: E402

REGISTRY = ROOT / "tools" / "data" / "tech_anchor_registry.json"

SEED_REPOS = (
    "huggingface/transformers",
    "tensorflow/tensorflow",
    "pytorch/pytorch",
    "ollama/ollama",
    "ggml-org/llama.cpp",
    "vllm-project/vllm",
    "langchain-ai/langchain",
    "opencv/opencv",
    "openai/whisper",
    "epochai/epoch",  # filtered by AI keywords if irrelevant
    "scikit-learn/scikit-learn",
    "HKUDS/DeepTutor",
    "facebookresearch/segment-anything",
    "roboflow/supervision",
    "microsoft/autogen",
    "sgl-project/sglang",
    "google-ai-edge/mediapipe",
    "jax-ml/jax",
    "mastra-ai/mastra",
    "mlflow/mlflow",
    "Kilo-Org/kilocode",
    "huggingface/diffusers",
    "huggingface/trl",
    "Genesis-Embodied-AI/genesis-world",
    "NVIDIA-NeMo/Speech",
    "windmill-labs/windmill",
    "state-spaces/mamba",
    "alibaba/MNN",
    "huggingface/peft",
    "huggingface/accelerate",
    "NVIDIA/TensorRT-LLM",
    "facebookresearch/sam2",
    "facebookresearch/sam3",
    "ultralytics/ultralytics",
    "deepseek-ai/DeepSeek-R1",
    "langchain-ai/langgraph",
    "crewAIInc/crewAI",
    "microsoft/DeepSpeed",
    "roboflow/rf-detr",
    "open-mmlab/mmdetection",
    "sktime/sktime",
    "triton-lang/triton",
    "vllm-project/vllm-omni",
    "google-ai-edge/LiteRT-LM",
    "vllm-project/semantic-router",
    "pytorch/rl",
    "flashinfer-ai/flashinfer",
    "modelcontextprotocol/servers",
    "openvinotoolkit/openvino",
    "radixark/miles",
    "microsoft/Megatron-LM",
    "open-mmlab/mmsegmentation",
    "Farama-Foundation/Minigrid",
    "langfuse/langfuse",
    "zeroclaw-labs/zeroclaw",
)

# 人工核過的實作型 AI repo（排除書籍、課程、清單、Prompt 合集）。
# 全部經 GitHub API 取得真實 metadata 與 README 後才寫入對照表。
CURATED_REPOS = (
    "tensorflow/tensorflow",
    "ollama/ollama",
    "Significant-Gravitas/AutoGPT",
    "huggingface/transformers",
    "AUTOMATIC1111/stable-diffusion-webui",
    "langgenius/dify",
    "open-webui/open-webui",
    "langchain-ai/langchain",
    "ggml-org/llama.cpp",
    "browser-use/browser-use",
    "openai/whisper",
    "rasbt/LLMs-from-scratch",
    "pytorch/pytorch",
    "vllm-project/vllm",
    "deepseek-ai/DeepSeek-R1",
    "infiniflow/ragflow",
    "OpenHands/OpenHands",
    "PaddlePaddle/PaddleOCR",
    "opencv/opencv",
    "rtk-ai/rtk",
    "unclecode/crawl4ai",
    "bytedance/deer-flow",
    "hiyouga/LlamaFactory",
    "unslothai/unsloth",
    "FoundationAgents/MetaGPT",
    "mem0ai/mem0",
    "scikit-learn/scikit-learn",
    "HKUDS/DeepTutor",
    "BerriAI/litellm",
    "ultralytics/ultralytics",
    "microsoft/autogen",
    "crewAIInc/crewAI",
    "MemPalace/mempalace",
    "run-llama/llama_index",
    "roboflow/supervision",
    "mudler/LocalAI",
    "HKUDS/nanobot",
    "milvus-io/milvus",
    "langchain-ai/langgraph",
    "ray-project/ray",
    "deepspeedai/DeepSpeed",
    "hpcaitech/ColossalAI",
    "HKUDS/LightRAG",
    "VectifyAI/PageIndex",
    "sgl-project/sglang",
    "chatchat-space/Langchain-Chatchat",
    "Tencent/WeKnora",
    "agentscope-ai/QwenPaw",
    "khoj-ai/khoj",
    "blakeblackshear/frigate",
    "langfuse/langfuse",
    "google-ai-edge/mediapipe",
    "microsoft/graphrag",
    "huggingface/diffusers",
    "CMU-Perceptual-Computing-Lab/openpose",
    "zeroclaw-labs/zeroclaw",
    "getzep/graphiti",
    "open-mmlab/mmdetection",
    "QwenLM/qwen-code",
    "labring/FastGPT",
    "mastra-ai/mastra",
    "mlflow/mlflow",
    "promptfoo/promptfoo",
    "deepset-ai/haystack",
    "SYSTRAN/faster-whisper",
    "lucidrains/vit-pytorch",
    "matterport/Mask_RCNN",
    "junyanz/pytorch-CycleGAN-and-pix2pix",
    "haotian-liu/LLaVA",
    "graphdeco-inria/gaussian-splatting",
    "Tencent/ncnn",
    "1Panel-dev/MaxKB",
    "microsoft/unilm",
    "huggingface/datasets",
    "huggingface/peft",
    "jina-ai/serve",
    "modelscope/FunASR",
    "Unity-Technologies/ml-agents",
    "huggingface/trl",
    "NVIDIA/Megatron-LM",
    "state-spaces/mamba",
    "NVIDIA/TensorRT-LLM",
    "NVIDIA-NeMo/Speech",
    "windmill-labs/windmill",
    "microsoft/AirSim",
    "pytorch/vision",
    "microsoft/agent-lightning",
    "arc53/DocsGPT",
    "emcie-co/parlant",
    "browser-use/browser-harness",
    "screenpipe/screenpipe",
    "huggingface/accelerate",
    "flashinfer-ai/flashinfer",
    "triton-lang/triton",
    "openvinotoolkit/openvino",
    "facebookresearch/segment-anything",
    "facebookresearch/sam3",
)

SEARCH_QUERIES = (
    "topic:transformers",
    "topic:llm",
    "topic:computer-vision",
    "topic:object-detection",
    "topic:segmentation",
    "topic:diffusion",
    "topic:rag",
    "topic:ai-agent",
    "topic:reinforcement-learning",
    "topic:speech-recognition",
    "topic:multimodal",
    "topic:inference",
)

AI_TOPICS = {
    "ai", "artificial-intelligence", "machine-learning", "deep-learning",
    "llm", "large-language-model", "transformers", "transformer", "rag",
    "retrieval-augmented-generation", "computer-vision", "object-detection",
    "segmentation", "diffusion", "diffusion-models", "multimodal", "embeddings",
    "reinforcement-learning", "speech-recognition", "asr", "tts", "agents",
    "ai-agent", "agentic", "robotics", "autonomous-driving", "generative-ai",
    "nlp", "foundation-models", "inference", "ssm", "mamba", "vision-language",
}
AI_PATTERN = re.compile(
    r"\b(?:ai|artificial intelligence|machine learning|deep learning|llm|"
    r"large language model|transformer|neural network|computer vision|"
    r"object detection|image segmentation|diffusion model|multimodal|"
    r"vision.language|retrieval augmented|rag|reinforcement learning|"
    r"speech recognition|text to speech|foundation model|inference engine|"
    r"embedding|agentic|autonomous driving|self.driving|robot|gpt|ssm|"
    r"state space model|generative ai|language model)\b",
    re.I,
)
NOISE_PATTERN = re.compile(
    r"awesome|survey|paper.?list|roadmap|curated.?list|portfolio|coursework|"
    r"assignment|tutorial|cheatsheet|interview|examples|sample code|"
    r"front.?end|checklist|video courses|stock|trading|money|marketing|"
    r"system.?prompt|prompt engineering|ppt|presentation|beginners|"
    r"resource|resources|free model|ponytail|paperless|jeecg",
    re.I,
)

# 代表性日期優先對應特定知名專案，其餘按星數分配。
PINNED = {
    # 補齊日期：同樣只使用已核過的真實高 star AI repo，且與既有錨點不重複。
    "2026-12-04": "huggingface/trl",
    "2026-12-03": "Unity-Technologies/ml-agents",
    "2026-12-02": "microsoft/unilm",
    "2026-12-01": "huggingface/datasets",
    "2026-11-26": "huggingface/peft",
    "2026-11-25": "jina-ai/serve",
    "2026-11-24": "modelscope/FunASR",
    "2026-11-22": "triton-lang/triton",
    "2026-11-30": "huggingface/transformers",
    "2026-11-29": "facebookresearch/sam3",
    "2026-11-28": "state-spaces/mamba",
    "2026-11-27": "HKUDS/DeepTutor",
    "2026-11-23": "deepseek-ai/DeepSeek-R1",
    "2026-11-16": "vllm-project/vllm",
    "2026-11-09": "sgl-project/sglang",
    "2026-11-02": "roboflow/supervision",
    "2026-10-26": "facebookresearch/segment-anything",
}


def is_ai_repo(repo: object) -> bool:
    name = str(getattr(repo, "full_name", "") or "")
    desc = str(getattr(repo, "description", "") or "")
    topics = {str(t).casefold() for t in (getattr(repo, "topics", None) or [])}
    blob = f"{name} {desc}"
    if NOISE_PATTERN.search(blob):
        return False
    if topics & AI_TOPICS:
        return True
    return bool(AI_PATTERN.search(desc))


def collect_candidates(sources: RepoSources) -> dict[str, object]:
    found: dict[str, object] = {}
    for name in SEED_REPOS:
        repo = sources.get_repo(name)
        if repo and repo.stars >= 1000 and is_ai_repo(repo):
            found[repo.full_name] = repo
    for query in SEARCH_QUERIES:
        repos, stats = sources.search_repos(
            query, per_page=50, min_stars=2000, sort="stars", order="desc"
        )
        print(f"[search] {query}: {stats.found}")
        for repo in repos:
            if repo.stars >= 1000 and is_ai_repo(repo):
                found.setdefault(repo.full_name, repo)
    return found


def safe_key(value: object) -> str:
    text = str(value or "").replace("\r\n", "\n")
    return text[:12000]


def collect_curated(sources: RepoSources) -> dict[str, object]:
    found: dict[str, object] = {}
    for name in CURATED_REPOS:
        repo = sources.get_repo(name)
        if repo is None:
            print(f"[missing] {name}")
            continue
        found[repo.full_name] = repo
    return found


def build() -> None:
    sources = RepoSources()
    candidates = collect_curated(sources)
    ranked = sorted(
        candidates.values(), key=lambda r: (-int(getattr(r, "stars", 0) or 0), r.full_name)
    )
    print("curated candidates:", len(ranked), "configured:", len(CURATED_REPOS))

    days = sorted(all_days(), reverse=True)
    needed = len(days)
    if len(ranked) < needed:
        raise RuntimeError(f"AI repo 候選不足：{len(ranked)} < {needed}")

    chosen: dict[str, object] = {}
    used: set[str] = set()
    for day, full_name in PINNED.items():
        if day in days and full_name in candidates:
            chosen[day] = candidates[full_name]
            used.add(full_name)
    for repo in ranked:
        if len(chosen) >= needed:
            break
        if repo.full_name in used:
            continue
        # 由新到舊分配，越新的日期配對越高 star 的專案。
        for day in days:
            if day not in chosen:
                chosen[day] = repo
                used.add(repo.full_name)
                break

    registry: dict[str, dict[str, object]] = {}
    for day in sorted(chosen):
        repo = chosen[day]
        readme = sources.fetch_readme(repo)
        readme = clean_readme(readme, 20000)
        repo.readme_text = readme
        repo.readme_excerpt = readme[:5000]
        repo.paper_urls = extract_paper_urls(readme)[:10]
        repo.sections = build_repo_sections(repo)
        registry[day] = {
            "full_name": repo.full_name,
            "html_url": repo.html_url,
            "description": repo.description,
            "stars": int(repo.stars or 0),
            "language": repo.language,
            "topics": list(repo.topics or []),
            "homepage": repo.homepage,
            "readme_excerpt": safe_key(readme),
            "paper_urls": list(repo.paper_urls),
            "sections": dict(repo.sections),
        }
        print(f"[anchor] {day}: {repo.full_name} stars={repo.stars} papers={len(repo.paper_urls)}")

    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("registry:", REGISTRY, "days:", len(registry))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("build",))
    args = parser.parse_args()
    if args.command == "build":
        build()


if __name__ == "__main__":
    main()
