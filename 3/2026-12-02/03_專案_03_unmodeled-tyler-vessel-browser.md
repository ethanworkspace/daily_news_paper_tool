# GitHub 專案 03：unmodeled-tyler/vessel-browser

- 日期：2026-12-02
- URL：https://github.com/unmodeled-tyler/vessel-browser
- 描述：Built from the ground-up for agents, Vessel Browser is an open source AI browser for Linux/Mac/Windows that provides a durable state, MCP control, and BYOK with full autonomous browsing. Use with Hermes Agent, OpenClaw, or connect to your favorite API provider.
- Stars：140  |  Forks：15  |  Language：TypeScript
- License：MIT
- Topics：agents, ai-agents, ai-browser, ai-browser-automation, ai-mcp-browser, ai-web-browser, autonomous-agents, byok, claude-mcp, codex-mcp, hermes-agent-mcp, linux, llm-agents, mac-universal, mcp-server, openclaw-mcp, web-browser
- 更新時間：2026-12-02T01:14:04+00:00
- 論文層級：未對應論文
- 配對論文：
- 品質分數：8/10 [implementation_signals]

## 在做什麼
Built from the ground-up for agents, Vessel Browser is an open source AI browser for Linux/Mac/Windows that provides a durable state, MCP control, and BYOK with full autonomous browsing. Use with Hermes Agent, OpenClaw, or connect to your favorite API provider.
Most AI tools can answer questions about the web. Vessel is for actually working on the web: reading pages, following links, comparing information, filling forms, tracking changes, and keeping longer browsing sessions organized.
- **Agent Transcript Dock** — floating transcript overlay anchored to the browser chrome; configurable display modes (off, summary, full) set in Settings; shows live agent thinking and status updates without occupying sidebar space
- **Page Diff / "What Changed?"** — Vessel remembers the last snapshot of a page and surfaces a `Changed` badge in the address bar when the title, headings, or main content differ on a later visit; expand it to see a compact summary of what changed since the last snapshot
- **What Changed Timeline** (Premium) — the sidebar Changes tab keeps a per-page history of recent change bursts, showing when each update was detected and a compact

主要語言：TypeScript；Topics：agents, ai-agents, ai-browser, ai-browser-automation, ai-mcp-browser, ai-web-browser, autonomous-agents, byok；Stars：140；License：MIT

## 技術
- **AI-assisted browsing** — ask Vessel to help with research, page reading, navigation, form work, and multi-step web tasks
- **Human-visible browser UI** — pages render like a normal browser so AI activity stays legible instead of disappearing into a hidden run
- **Command Bar** (`Ctrl+L`) — a secondary operator surface for harness-driven workflows and future runtime commands
- **Supervisor Sidebar** (`Ctrl+Shift+L`) — live supervision across ten tabs, including a durable Run Inbox, conversation Threads, approvals, checkpoints, changes, and Research
- **Chat Assistant** — built-in conversational AI in the sidebar Chat tab; supports Anthropic, OpenAI, Ollama, llama.cpp, Mistral, xAI, Google Gemini, OpenRouter, and any OpenAI-compatible endpoint; reads the current page automatically; has full access to the same browser tools as external agents; multi-turn session history; configure provider, model, and API key in Settings
- **Skills** (Premium) — reusable browser skills in the sidebar Skills tab; import, view, run, or delete skills the built-in agent can use for research, shopping, and site-specific workflows
- **Research Desk** (Beta) — a dedicated sidebar Research tab for structu

## 架構
[code block omitted]
Each browser tab is a separate `WebContentsView` managed by the main process. The browser chrome (SolidJS) runs in its own view layered on top. All communication between renderer and main goes through typed IPC channels via `contextBridge`.
The sidebar Skills tab renders skill forms entirely in the renderer and passes the rendered prompt to the built-in agent via the same `query()` path used by the Chat tab — no additional IPC surface is needed. The Changes tab reads the current page's diff timeline through IPC and unlocks persisted history for Premium users. The Research tab has a dedicated IPC surface for its state machine: briefing is available to everyone, while objective approval, parallel browser sub-agents, report synthesis, and markdown export are Premium-gated during the beta.

## README 摘錄（節選）
```text
# Vessel: Your AI-Powered Browser
Vessel is a simple, clean web browser with an AI assistant built in. Browse the web normally, then ask Vessel to help research, navigate pages, summarize what you are reading, fill forms, or keep track of longer tasks.
Unlike invisible browser automation, Vessel shows you what the AI is doing in a real browser window. You can follow along, approve important actions, pause or redirect the work, and take over whenever you want.
- **A familiar browser, with AI help nearby** — tabs, bookmarks, reader mode, downloads, and a sidebar assistant for web tasks
- **Great for longer browsing sessions** — durable conversation threads, a cross-source run inbox, named sessions, checkpoints, notes, bookmarks, and page changes make interrupted work recoverable
- **You stay in control** — review what the AI is doing, approve sensitive actions once or for a scoped run/domain, reject with steering, undo recent changes, and switch back to manual browsing at any time
- **Open source and extensible** — built on Chromium, with advanced automation support for MCP clients and agent tools when you need it
Linux is the most mature install target today. macOS release packaging is available from source.
_Vessel is in active development. Treat it as early software, especially for sensitive browsing or account access._
https://github.com/user-attachments/assets/0a72b48a-873a-4eb0-b8f2-23e34d8472c4
## Quick Start
Want the complete AI toolkit from day one? Start a 7-Day Free Trial of Vessel Premium — $5.99/mo (https://vesselpremium.quantaintellect.com/checkout).
### Fastest Install Today
Linux AppImage from GitHub Releases:
1. Download the latest `Vessel- -x64.AppImage`
2. Mark it executable: `chmod +x Vessel-*.AppImage`
3. Launch it: `./Vessel-*.AppImage`
4. Open Settings (`Ctrl+,`) to choose your AI provider and review advanced connection options
### Install via npm
[code block omitted]
Or run it directly without installing:
[code block omitted]
### Source Install
[code block omitted]
### Development From Source
Vessel development uses Node.js 22. If you use `fnm`, run `fnm use` from the repo root to pick up `.node-version`.
[code block omitted]
If you want extra local AI tracing in development, create an optional `src/main/telemetry/trace-logger.local.cjs` file. Vessel will load it only in local dev builds, and packaged production builds ignore it.
### Why Vessel?
Most AI tools can answer questions about the web. Vessel is for actually working on the web: reading pages, following links, comparing information, filling forms, tracking changes, and keeping longer browsing sessions organized.
Vessel keeps that work visible. The AI uses a real browser, so you can see the pages it opens, the choices it makes, and the places where it needs your approval. You are never stuck watching a hidden automation run or guessing what happened after the fact.
For power users and developers, the same foundation also supports external agents, MCP clients, persistent sessions, checkpoints, and browser automation workflows.
## Features
- **AI-assisted browsing** — ask Vessel to help with research, page reading, navigation, form work, and multi-step web tasks
- **Human-visible browser UI** — pages render like a normal browser so AI activity stays legible instead of disappearing into a hidden run
- **Command Bar** (`Ctrl+L`) — a secondary operator surface for harness-driven workflows and future runtime commands
- **Supervisor Sidebar** (`Ctrl+Shift+L`) — live supervision across ten tabs, including a durable Run Inbox, conversation Threads, approvals, checkpoints, changes, and Research
- **Chat Assistant** — built-in conversational AI in the sidebar Chat tab; supports Anthropic, OpenAI, Ollama, llama.cpp, Mistral, xAI, Google Gemini, OpenRouter, and any OpenAI-compatible endpoint; reads the current page automatically; has full access to the same browser tools as external agents; multi-turn session history; configure provider, model, and API key in S
```
