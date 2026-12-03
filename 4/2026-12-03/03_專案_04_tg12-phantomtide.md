# GitHub 專案 04：tg12/phantomtide

- 日期：2026-12-03
- URL：https://github.com/tg12/phantomtide
- 描述：Global maritime intelligence platform for real-time vessel tracking, AIS data analysis, sanctions monitoring, shipping routes, port activity, anomaly detection, OSINT analytics, and geospatial insights
- Stars：129  |  Forks：18  |  Language：unknown
- License：
- Topics：ais, anomaly-detection, geospatial, intelligence, maritime, maritime-intelligence, osint, sanctions, shipping, vessel-tracking
- 更新時間：2026-12-02T09:06:26+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：4/10 [no_language]

## 在做什麼
Phantom Tide 是一個面向海事與航空情報分析師的地理空間 OSINT 平台，整合 AIS 船舶追蹤、制裁監控、航線與港口活動、異常偵測以及多源訊號，幫助使用者快速辨識哪些事件值得關注並提供其背景脈絡。平台透過跨來源評分、時間新鮮度顯示與一鍵取得情境資訊的工作流程，將雜訊降低、提升決策效率。它支援即時船舶追蹤、AIS 資料分析、制裁名單比對、航線規劃、港口作業監控、熱偵測與船舶覆蓋差距、HF 接收器、潮汐站及海岸高程等資訊層，並提供分析師筆記、公共受限空氣域 feed 以及工作區同步與新鮮度狀態機制。

## 技術
根據 README，Phantom Tide 的可見技術包括：前端使用互動式地圖（如 Mapbox/Leaflet）呈現多層資料，後端提供 RESTful API（例如 /api/notebook/entries、/api/public/aircraft/restricted-airspace-crossings）供資料查詢與筆記匯出；資料來源由收集器（collector）負責擷取 AIS、熱偵測、潮汐、海岸高程、HF 接收器等訊號，並發布至後端服務；平台採用工作區同步機制，僅在使用者手動刷新或開啟即時模式時才套用新狀態，透過背景輕量可見車道變更標記偵測後端變更；採用分層新鮮度標示（Live、Degraded、Stale、Tier‑limited、New data available、Live paused）來明確資料時效；筆記功能依據使用者等級設定上限（Starter 50、Premium 500、Enterprise 無限），並提供 CSV 匯出與摘要 API；公開受限空氣域 feed 為簡單的 who/what/where/when 結構，可透過 sample_after 水印輪詢。未見明確語言或框架說明，僅從 API 與地圖層推斷可能採用 JavaScript/TypeScript 前端與 Python 或 Node.js 後端。

## 架構
根據 README 描述，可推論的系統架構包含以下主要模組：資料收集器負責從公開訊號（AIS、熱偵測、潮汐、海岸高程、HF 接收器等）擷取原始資料並標準化後送至後端服務；後端服務提供資料儲存（可能包含時序資料庫與空間資料庫）、API 層（筆記、受限空氣域、工作區狀態等）以及同步調度器，負責根據不同來源的更新頻率標示資料的新鮮度狀態；前端呈現互動式地圖工作區，使用者可切換圖層（船舶、航空、熱偵測、潮汐、海岸高程、基礎設施等），點擊事件彈出詳細資訊並可加入個人筆記本；筆記模組儲存使用者標註的事件、備註與標籤，支援過濾、匯出與摘要查詢；工作區同步機制透過背景偵測可見車道變更來判斷是否需要套用後端新狀態，維持穩定的分析師視圖；分層新鮮度與等級閘機制在 API 響應中帶回狀態欄位，前端依此顯示對應圖示或提示。由於 README 主要說明功能與使用流程，內部資料庫選擇、訊息佈署或微服務劃分未具體揭露，以上架構說明僅基於可觀察的介面與工作流程進行合理推斷。

## README 摘錄（節選）
```text
# Phantom Tide
Cross-domain maritime and airspace intelligence from open signals.
--- 
Phantom Tide is a geospatial OSINT tool for analysts who need to answer one
question quickly: what deserves attention right now, and why?
Three jobs:
1. Rank cross-source hotspots instead of showing every signal as equal.
2. Keep time, freshness, and degraded-state truth visible.
3. Move from map anomaly to usable context in a few clicks.
- Scores overlap between sources instead of treating every feed as a
separate product.
- Defaults to a stable analyst workspace instead of a noisy auto-refreshing
map.
- Surfaces aircraft as an analyst workflow with mission cues, watchlist
context, and map-focus jumps, not a passive ADS-B layer.
- Classifies maritime communications by type so radio checks do not read
like incidents.
- Ships fast pivots: proximity query, Area Intelligence Report, and
infrastructure-aware thermal context.
- Exposes stale, degraded, cached, and tier-limited states directly instead
of flattening them into a healthy-looking map.
What this public repository is:
- Public docs, release notes, screenshots, and feedback intake.
- Not the full application codebase.
- Use the hosted product and the docs here to evaluate the workflow and
release line.
Current release: **v2.3.4** - UKMTO warning accuracy in the live map and the
history view, and removal of unused collectors and endpoints.
Release highlights:
- UKMTO incident times taken from the warning text when the listed time is
impossible, and renumbered warnings shown once.
- The history view shows the latest version of re-issued or corrected warnings.
- Unused SATCOM and MSCIO code retired; the undocumented FAA special-use
airspace alias removed in favour of the restricted-airspace endpoint.
Next tracked release: **v2.3.5**
Tracked next-release additions:
- Trusted coast-station and rescue-endpoint geometry registry to draw more
DSC counterpart links directly on the map.
- Analyst filters for DSC class, counterpart type, and unresolved geometry.
- Continued reduction of mixed-workspace ambiguity under degraded backend
pressure.
Live: phantom.labs.jamessawyer.co.uk (https://phantom.labs.jamessawyer.co.uk)
--- 
## What's New in v2.0
### Analyst Notebook
Each authenticated user now has a personal notebook. Any event visible on the
dashboard — vessel contact, aircraft track, thermal detection, airspace notice,
convergence hypothesis, nav warning, or piracy incident — can be saved with
a timestamp, optional free-text note, and user-applied tags.
The notebook is a saved-evidence dossier, not a feed. It persists across
sessions, is private to the user, and is queryable and exportable.
- `Add to Notebook` appears on every event popup and detail panel.
- Saving a duplicate returns the existing entry rather than creating noise.
- `GET /api/notebook/entries` returns the user's full notebook, filterable by
source, tag, and date range.
- `GET /api/notebook/export` streams a CSV of event_id, source_id,
display_name, user_note, and tags.
- `GET /api/notebook/summary` returns per-source entry counts for the
sidebar panel.
- Tier-gated: Starter 50 entries, Premium 500, Enterprise unlimited.
### Faster Load Times
- World-scale map layer requests now load in under 50ms, down from several
seconds on the previous release.
- Workspace startup latency reduced on busy deployments: shared state syncs
no longer rebuild streaming data when only reference or health state changed.
- Thermal-vessel gap batch operations stay within memory budget without
degrading spatial matching coverage.
### Extended Coverage
- **Tide stations**: near-real-time water levels at a curated set of strategic
ports and chokepoints. Each station snapshot includes observed level,
prediction deviation, datum, and port context. Toggleable sidebar layer;
deviation visible in the detail panel.
- **Coastal elevation context**: low-elevation coastal zone data at the same
strategic port set. Surfaces in the Layers panel and in Area Intellige
```
