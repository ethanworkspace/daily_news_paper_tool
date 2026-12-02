# GitHub 專案 03：microsoft/edgeai-for-beginners

- 日期：2026-12-01
- URL：https://github.com/microsoft/edgeai-for-beginners
- 描述：This course is designed to guide beginners through the exciting world of Edge AI, covering fundamental concepts, popular models, inference techniques, device-specific applications, model optimization, and the development of intelligent Edge AI agents.
- Stars：1930  |  Forks：493  |  Language：Jupyter Notebook
- License：MIT
- Topics：
- 更新時間：2026-12-01T13:13:25+00:00
- 論文層級：未對應論文
- 配對論文：
- 品質分數：7/10 

## 在做什麼
This course is designed to guide beginners through the exciting world of Edge AI, covering fundamental concepts, popular models, inference techniques, device-specific applications, model optimization, and the development of intelligent Edge AI agents.
Welcome to **EdgeAI for Beginners** – your comprehensive journey into the transformative world of Edge Artificial Intelligence. This course bridges the gap between powerful AI capabilities and practical, real-world deployment on edge devices, empowering you to harness AI's potential directly where data is generated and decisions need to be made.

主要語言：Jupyter Notebook；Stars：1930；License：MIT

## 技術
SLMs like Phi-4, Mistral-7B, and Gemma are optimized versions of larger LLMs—trained or distilled for:
- **Reduced memory footprint**: Efficient use of limited edge device memory
- **Lower compute demand**: Optimized for CPU and edge GPU performance
- **Faster startup times**: Quick initialization for responsive applications
They unlock powerful NLP capabilities while meeting the constraints of:
- **Embedded systems**: IoT devices and industrial controllers
- **Mobile devices**: Smartphones and tablets with offline capabilities
- **IoT Devices**: Sensors and smart devices with limited resources
- **Edge servers**: Local processing units with limited GPU resources
- **Personal Computers**: Desktop and laptop deployment scenarios

## 架構
| Module | Topic | Focus Area | Key Content | Level | Duration |
|--------|-------|------------|-------------|--------|----------|
| 📖 00 (./introduction.md) | Introduction to EdgeAI (./introduction.md) | Foundation & Context | EdgeAI Overview • Industry Applications • SLM Introduction • Learning Objectives | Beginner | 1-2 hrs |
| 📚 01 (./Module01/) | EdgeAI Fundamentals (./Module01/README.md) | Cloud vs Edge AI comparison | EdgeAI Fundamentals • Real World Case Studies • Implementation Guide • Edge Deployment | Beginner | 3-4 hrs |
| 🧠 02 (./Module02/) | SLM Model Foundations (./Module02/README.md) | Model families & architecture | Phi Family • Qwen Family • Gemma Family • BitNET • μModel • Phi-Silica | Beginner | 4-5 hrs |
| 🚀 03 (./Module03/) | SLM Deployment Practice (./Module03/README.md) | Local & cloud deployment | Advanced Learning • Local Environment • Cloud Deployment | Intermediate | 4-5 hrs |
| ⚙️ 04 (./Module04/) | Model Optimization Toolkit (./Module04/README.md) | Cross-platform optimization | Introduction • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Workflow Synthesis | Intermediate | 5-6 hrs |
| 🔧 05 (./Module05/) | SLMOps Production (./Module05/README.m

## README 摘錄（節選）
```text
# EdgeAI for Beginners
(https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
(https://GitHub.com/microsoft/edgeai-for-beginners/issues)
(https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
(http://makeapullrequest.com)
(https://GitHub.com/microsoft/edgeai-for-beginners/watchers)
(https://GitHub.com/microsoft/edgeai-for-beginners/fork)
(https://GitHub.com/microsoft/edgeai-for-beginners/stargazers)
(https://discord.gg/nTYy5BXMWG)
Follow these steps to get started using these resources:
1. **Fork the Repository**: Click (https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clone the Repository**: `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. **Join The Azure AI Foundry Discord and meet experts and fellow developers** (https://discord.com/invite/ByRwuEEgH4)
### 🌐 Multi-Language Support
#### Translations maintained with Co-op Translator (https://github.com/Azure/co-op-translator)
Arabic (./translations/ar/README.md) | Bengali (./translations/bn/README.md) | Bulgarian (./translations/bg/README.md) | Burmese (Myanmar) (./translations/my/README.md) | Chinese (Simplified) (./translations/zh-CN/README.md) | Chinese (Traditional, Hong Kong) (./translations/zh-HK/README.md) | Chinese (Traditional, Macau) (./translations/zh-MO/README.md) | Chinese (Traditional, Taiwan) (./translations/zh-TW/README.md) | Croatian (./translations/hr/README.md) | Czech (./translations/cs/README.md) | Danish (./translations/da/README.md) | Dutch (./translations/nl/README.md) | Estonian (./translations/et/README.md) | Finnish (./translations/fi/README.md) | French (./translations/fr/README.md) | German (./translations/de/README.md) | Greek (./translations/el/README.md) | Hebrew (./translations/he/README.md) | Hindi (./translations/hi/README.md) | Hungarian (./translations/hu/README.md) | Indonesian (./translations/id/README.md) | Italian (./translations/it/README.md) | Japanese (./translations/ja/README.md) | Kannada (./translations/kn/README.md) | Khmer (./translations/km/README.md) | Korean (./translations/ko/README.md) | Lithuanian (./translations/lt/README.md) | Malay (./translations/ms/README.md) | Malayalam (./translations/ml/README.md) | Marathi (./translations/mr/README.md) | Nepali (./translations/ne/README.md) | Nigerian Pidgin (./translations/pcm/README.md) | Norwegian (./translations/no/README.md) | Persian (Farsi) (./translations/fa/README.md) | Polish (./translations/pl/README.md) | Portuguese (Brazil) (./translations/pt-BR/README.md) | Portuguese (Portugal) (./translations/pt-PT/README.md) | Punjabi (Gurmukhi) (./translations/pa/README.md) | Romanian (./translations/ro/README.md) | Russian (./translations/ru/README.md) | Serbian (Cyrillic) (./translations/sr/README.md) | Slovak (./translations/sk/README.md) | Slovenian (./translations/sl/README.md) | Spanish (./translations/es/README.md) | Swahili (./translations/sw/README.md) | Swedish (./translations/sv/README.md) | Tagalog (Filipino) (./translations/tl/README.md) | Tamil (./translations/ta/README.md) | Telugu (./translations/te/README.md) | Thai (./translations/th/README.md) | Turkish (./translations/tr/README.md) | Ukrainian (./translations/uk/README.md) | Urdu (./translations/ur/README.md) | Vietnamese (./translations/vi/README.md)
> **Prefer to Clone Locally?**
> 
> This repository includes 50+ language translations which significantly increases the download size. To clone without translations, use sparse checkout:
> 
> **Bash / macOS / Linux:**
> 
[code block omitted]
> 
> **CMD (Windows):**
> 
[code block omitted]
> 
> This gives you everything you need to complete the course with a much faster download.
** If you wish to have additional translations languages supported are listed here (https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduction
Welcome to **EdgeAI for Beginners** – your comprehensive journey into the transformative world of Edge Artificial Intelligence. This course bridges the ga
```
