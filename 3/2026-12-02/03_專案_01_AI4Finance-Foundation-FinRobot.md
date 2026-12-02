# GitHub 專案 01：AI4Finance-Foundation/FinRobot

- 日期：2026-12-02
- URL：https://github.com/AI4Finance-Foundation/FinRobot
- 描述：FinRobot: An Open-Source AI Agent Platform for Financial Applications using Large Language Models
- Stars：8501  |  Forks：1439  |  Language：Python
- License：Apache-2.0
- Topics：aiagent, chatgpt, finance, fingpt, large-language-models, multimodal-deep-learning, prompt-engineering, robo-advisor
- 更新時間：2026-12-01T10:29:23+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2405.14767
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
FinRobot 是一個開源的 AI 代理平台，專為金融應用設計，利用大型語言模型結合金融工具、量化模型、確定性計算與多代理工作流程，構建可用於決策的金融系統。其目標使用者包括股票研究員、量化交易員、風險分析師、投資銀行家、私募股權專家與財富管理顧問等，他們需要在股票研究、量化交易、風險分析、投資銀行、私募股權與財富管理等高風險金融決策中獲得可追溯、可驗證的分析報告。平台的核心理念是「模型負責推理、軟體負責計算、代理負責協調、系統負責驗證」，使得即使更換底層模型，金融基礎設施仍能保證結果的可靠性與可重現性。

## 技術
FinRobot 以 Python 為主要實作語言，隨著版本演進採用不同的代理框架：V0 使用 AutoGen，V1 使用 OpenAI Agents SDK，V2（生產版）使用 PydanticAI，V3 正在開發中採用 DeepSeek-Harness。後端採用 FastAPI 與 PydanticAI 提供 API，前端以 React 19、Vite 6、Zustand 以及 Tauri/Rust 框架構建跨平台桌面應用，資料層使用 SQLite。平台內建 32 個純 Python 確定性運算子（涵蓋估值與審計），7 個協調器，7 種資料提供者（FMP、Finnhub、yfinance、SEC EDGAR、Adanos、NewsAggregator、FX），並提供 56 個金融分析師劇本（playbook）供代理調用。

## 架構
FinRobot 的架構分為三個主要版本，共享同一金融領域層。V2（finrobot_desktop）為生產桌面應用，採用 Lead Agent 統籌五個角色導向的管線代理（資料、分析、建模、合成、報告）與三個辯論代理（看多、看空、判斷），透過管線驅動的執行引擎完成從市場數據、公司檔案到估值、辯論與投資委員會風格報告的完整流程。確定性計算與 LLM 敘事嚴格分離：所有財務數字由純 Python 運算子產生，LLM 負責推理、解釋與報告撰寫。資料透過多提供者容錯機制獲取，結果經由 provenance 追蹤與驗證模組確保可追溯。V1 為基於 FastAPI 的自托管網頁應用，V0 則是以 AutoGen 為基礎的教學參考實作。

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
