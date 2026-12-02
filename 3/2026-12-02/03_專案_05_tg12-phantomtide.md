# GitHub 專案 05：tg12/phantomtide

- 日期：2026-12-02
- URL：https://github.com/tg12/phantomtide
- 描述：Global maritime intelligence platform for real-time vessel tracking, AIS data analysis, sanctions monitoring, shipping routes, port activity, anomaly detection, OSINT analytics, and geospatial insights
- Stars：131  |  Forks：18  |  Language：unknown
- License：
- Topics：ais, anomaly-detection, geospatial, intelligence, maritime, maritime-intelligence, osint, sanctions, shipping, vessel-tracking
- 更新時間：2026-12-01T14:33:47+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：4/10 [no_language]

## 在做什麼
Phantom Tide 是一個面向海事與航空情報分析師的地理空間 OSINT 平台，提供近實時的船舶 AIS 追蹤、制裁監控、航線與港口活動分析、異常偵測以及多源地理空間洞察。透過跨來源評分機制，將不同訊號的重疊度轉化為可操作的熱點，協助使用者快速判斷何時何地需要關注。平台同時支援個人筆記本、分層資訊（如潮位站、海岸高程、熱偵測與船舶間隙區、能源基礎設施、海冰、HF 接收器等），以及公開的受限空間穿越 API，讓分析師在穩定的工作區中結合即時、過時、降級或受層級限制的資訊，快速從地圖異常移至具體情境報告。

## 技術
平台透過 RESTful API 公開資料端點（如 /api/notebook/entries、/api/public/aircraft/restricted-airspace-crossings），後端負責從 AIS、NOAA 海象與深度資料、KiwiSDR HF 接收器、收集器發布的基礎設施資料集等多來源擷取並進行時間戳記與新鮮度標記（Live、Degraded、Stale、Tier‑limited）。前端使用地圖圖層技術（向量/ raster 圖層）呈現船舶、航空機、熱偵測與潮位等資料，並實作評分聚合演算法將多來源重疊權重與證據計數結合，產出評分收斂區。此外，系統採用快取與分層存取機制，提供 Starter/Premium/Enterprise 不同資料量上限，並透過工作區同步與手動重新整理控制資料更新頻率。

## 架構
資料擷取層（AIS 收集器、NOAA 海象與深度服務、KiwiSDR HF 接收器、收集器發布的基礎設施與海岸站資料）、處理與評分層（時間戳記、新鮮度判斷、跨來源評分聚合、熱點與異常偵測演算法）、存儲與快取層（ tier‑limited 配額、快取過期與降級狀態標記）、API 服務層（提供筆記本、公開受限空間穿越、內部事件查詢等端點）、前端工作區層（基於網頁的 Mapbox/Leaflet 地圖介面、圖層面板、分析師筆記本、警報橫幅與彈出視窗）。資料流程為：外部來源 → 擷取與標準化 → 新鮮度與品質評估 → 評分聚合 → 快取存儲 → API 供前端查詢 → 前端依使用者選取的圖層與工作區狀態渲染地圖、觸發警報或寫入筆記本。由於此倉庫僅含文件與發行說明，完整的後端實作細節未在 README 中揭露，上述架構為根據所述功能與資料流的合理推斷。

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
Current release: **v2.3.3** - expanded marine-warning coverage, selected-position
seabed context, and bounded historical tsunami and wildfire reference layers.
Release highlights:
- MET Norway marine-warning polygons for Norwegian, Svalbard, and Barents waters.
- NOAA GEBCO modeled depth context for selected maritime positions.
- Optional NOAA historical-tsunami and French wildfire-history layers, kept
distinct from live warning and detection feeds.
Next tracked release: **v2.3.4**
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
strategic port set. Surfaces in the Layers panel and in Area Intelligence
Reports to show which ports sit in low-elevatio
```
