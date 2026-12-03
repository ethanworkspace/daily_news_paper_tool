# GitHub 專案 01：AI4Finance-Foundation/FinRobot

- 日期：2026-12-03
- URL：https://github.com/AI4Finance-Foundation/FinRobot
- 描述：FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models
- Stars：8507  |  Forks：1441  |  Language：Python
- License：Apache-2.0
- Topics：aiagent, chatgpt, finance, fingpt, large-language-models, multimodal-deep-learning, prompt-engineering, robo-advisor
- 更新時間：2026-12-02T20:05:44+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2405.14767
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
FinRobot 是一個開源的 AI 代理平台，利用大型語言模型結合金融工具、量化模型、確定性計算與多代理工作流，打造可用於決策的金融應用。其核心理念是「模型推理、軟體計算、代理協調、系統驗證」，適用於股票研究、量化交易、風險分析、投資銀行、私募股權、財富管理等高風險金融決策，服務對象為金融分析師、量化研究員、機構投資者與學術研究者。

## 技術
FinRobot 的技術棧以 Python 為主語言，後端使用 PydanticAI 與 FastAPI 構建型別安全的代理運行時，前端採 React 19、Vite 6、Zustd 與 Tauri/Rust 打造跨平台桌面應用；資料層透過 SQLite 持久化，並整合 FMP、Finnhub、yfinance、SEC EDGAR、Adanos、NewsAggregator 與 FX 等七種資料提供者；代理框架經歷 V0（AutoGen）、V1（OpenAI Agents SDK）與 V2（PydanticAI）演進，未來規劃 V3 將採用 DeepSeek-Harness；核心包含 32 個純 Python 確定性運算子與 7 個協調器，支援多代理工作流與可追溯的財務計算。

## 架構
FinRobot V2 的架構採用分層設計：最底層為金融領域層，提供工具、工作流、確定性計算與決策能力；上層為代理運行層，由 PydanticAI 管理的 Lead Agent 透過管線式執行引擎協調五種角色型子代理（資料、分析、建模、合成、報告）與三種辯論代理（看多、看空、判斷）；每個子代理呼叫對應的純 Python 運算子產生確定性數值（如 DCF、DDM、LBO、WACC、蒙特卡羅），再由大型語言模型負責推理、敘述與報告撰寫；資料流從多個提供者抓取市場與基本面資料，經過失效轉移機制進入資料代理，再傳遞給分析與建模代理；最終由報告代理生成可追溯的 HTML/PDF 報告，整個過程在 FastAPI 後端與 React/Tauri 前端之間透過 API 進行互通，支援桌面應用、本地網頁 UI 及 CLI 三種運行方式。

## README 摘錄（節選）
```text
# FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models
(https://pepy.tech/project/finrobot)
(https://pepy.tech/project/finrobot)
(https://discord.gg/trsr8SXpW5)
(https://www.python.org/downloads/)
(https://pypi.org/project/finrobot/)
(https://github.com/AI4Finance-Foundation/FinRobot/releases/tag/desktop-v0.1.0)
** FinRobot** is an open-source **agentic AI framework for financial decision intelligence**. It combines foundation models with financial tools, quantitative models, deterministic computation, and multi-agent workflows to build decision-grade financial applications.
Its core principle is simple: **models reason, software computes, agents orchestrate, and systems verify.** Models can be replaced; the surrounding financial infrastructure — tools, workflows, validation, provenance, and evaluation — is what makes the system reliable.
Unlike the single-model paradigm of **FinGPT** (https://github.com/AI4Finance-Foundation/FinGPT), FinRobot supports end-to-end agentic workflows for **equity research, quantitative trading, risk analysis, investment banking, private equity, wealth management, and other high-stakes financial decisions**.
Whitepaper on arXiv (https://arxiv.org/abs/2405.14767) · Official Academic Page (https://ai4finance.org/research/finrobot-open-source-ai-agent.html)
(https://discord.gg/trsr8SXpW5)
--- 
## Where to start
FinRobot is three projects sharing one financial domain layer. They are not three versions of the same thing competing for your attention — they serve different purposes.
| Directory | Version | What it is | Use it for |
|:---|:---|:---|:---|
| **`finrobot_desktop/` (./finrobot_desktop/)** | V2 | **Production** — the real agent system. Native desktop research workstation on PydanticAI + FastAPI + React/Tauri | Actual research work. This is the one to use if you want output you can act on |
| **`finrobot_equity/` (./finrobot_equity/)** | V1 | **Web app** — a self-hosted report generator with a FastAPI interface | Standing up a browser-based service that turns a ticker into a shareable HTML/PDF report |
| **`finrobot_autogen/` (./finrobot_autogen/)** | V0 | **Educational** — the original AutoGen library, the codebase behind the whitepaper | Learning how financial agents are wired together, teaching, and reproducing the paper. Not intended for production use |
`pip install finrobot` installs the V0 package. Its source moved into `finrobot_autogen/`, but the import name did not change — every existing `from finrobot... import ...` keeps working.
--- 
## 🧬 Architecture Evolution
FinRobot evolves alongside the rapid development of AI-agent frameworks. Rather than being tied to a single agent stack, each generation explores how emerging agent architectures can improve financial analysis, research, and decision-making.
| Version | Agent Framework | Project | Maturity | Focus |
|---|---|---|---|---|
| **V0** | AutoGen | `finrobot_autogen/` (./finrobot_autogen/) | Educational / reference | The original FinRobot multi-agent architecture for financial applications |
| **V1** | OpenAI Agents SDK | `finrobot_equity/` (./finrobot_equity/) | Self-hosted web app | Equity-research agents, financial analysis, valuation, and automated report generation |
| **V2** | PydanticAI | `finrobot_desktop/` (./finrobot_desktop/) | **Production** — also hosted at finrobot.ai/v2 (https://finrobot.ai/v2) | Structured, type-safe agent workflows for professional equity research |
| **V3** | DeepSeek-Harness | FinRobot V3 | In development | More autonomy inside the same verification constraints |
All three are open source. **V2 is the production system** — the deterministic compute engine, the provenance guarantees, and the agent orchestration described below all live there. V0 is kept because it is small enough to read and learn from, not because it is the recommended way to run research today.
> **Our philosophy:** FinRobot is not defined by any single agent framework. We continuous
```
