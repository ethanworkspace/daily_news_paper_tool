# GitHub 專案 04：mayurrawte/searoute-ts

- 日期：2026-11-22
- URL：https://github.com/mayurrawte/searoute-ts
- 描述：Shortest sea route between any two points on Earth. TypeScript library with the 2025 Eurostat maritime network, canal/strait restrictions (Suez, Panama, Bab-el-Mandeb…), vessel-draft gating, K-shortest alternatives, multi-leg waypoints, and ETA from speed.
- Stars：10  |  Forks：7  |  Language：JavaScript
- License：MIT
- Topics：dijkstra, eurostat, geojson, javascript, logistics, maritime, nautical-miles, panama-canal, port-to-port, sea-route, searoute, ship-routing, shipping, shipping-lanes, shortest-path, suez-canal, supply-chain, typescript, vessel-routing, voyage-planning
- 更新時間：2026-10-14T18:33:38+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：6/10 [implementation_signals, stale_backfill]

## 在做什麼
Shortest sea route between any two points on Earth. TypeScript library with the 2025 Eurostat maritime network, canal/strait restrictions (Suez, Panama, Bab-el-Mandeb…), vessel-draft gating, K-shortest alternatives, multi-leg waypoints, and ETA from speed.
# searoute-ts
> **Shortest sea route between any two points on Earth.** A TypeScript / JavaScript
> library for maritime route planning, port-to-port distance, ETA estimation, and
> shipping-lane visualisation — powered by the 2025 Eurostat maritime network.
(https://www.npmjs.com/package/searoute-ts)
(https://www.npmjs.com/package/searoute-ts)
(https://github.com/mayurrawte/searoute-ts/actions/workflows/ci.yml)
(https://github.com/mayurrawte/searoute-ts/blob/main/LICENSE)
(https://www.npmjs.com/package/searoute-ts)
[code block omitted]
[code block omitted]
** 🗺️ Try the interactive demo (https://mayurrawte.github.io/searoute-ts/)** — click two points on a map and see the route, with all opt

主要語言：JavaScript；Topics：dijkstra, eurostat, geojson, javascript, logistics, maritime, nautical-miles, panama-canal；Stars：10；License：MIT

## 技術
[code block omitted]

## 架構
(https://github.com/mayurrawte/searoute-ts/actions/workflows/ci.yml)
** `Cannot find module '…/searoute-ts/dist/lib/utils'` on 1.x?** 1.x (up to

## README 摘錄（節選）
```text
# searoute-ts
> **Shortest sea route between any two points on Earth.** A TypeScript / JavaScript
> library for maritime route planning, port-to-port distance, ETA estimation, and
> shipping-lane visualisation — powered by the 2025 Eurostat maritime network.
(https://www.npmjs.com/package/searoute-ts)
(https://www.npmjs.com/package/searoute-ts)
(https://github.com/mayurrawte/searoute-ts/actions/workflows/ci.yml)
(https://github.com/mayurrawte/searoute-ts/blob/main/LICENSE)
(https://www.npmjs.com/package/searoute-ts)
[code block omitted]
[code block omitted]
** 🗺️ Try the interactive demo (https://mayurrawte.github.io/searoute-ts/)** — click two points on a map and see the route, with all options live. (source (https://github.com/mayurrawte/searoute-ts/tree/main/examples/web-demo))
** 📏 Port-to-port sea distances (https://mayurrawte.is-a.dev/searoute-ts/routes/)** — distance, sailing time and canal passages for common routes between major ports.
> Works from plain JavaScript too — the package ships compiled `.js` plus
> `.d.ts` declarations. The `-ts` in the name is for searchability, not a
> language requirement.
--- 
## Why searoute-ts
- 🚢 **Realistic shipping routes**, not great-circle lines through Eurasia.
- 🗺️ **Returns GeoJSON** — drop straight into Leaflet, Mapbox, deck.gl, MapLibre.
- 🌊 **2025 Eurostat marnet** with explicit Suez, Panama, Bab-el-Mandeb,
Malacca, Gibraltar, Dover, Kiel, Corinth, Bering, Magellan, NW/NE Passage labels.
- 🚫 **Canal & strait restrictions** — force Cape of Good Hope during a Red Sea
disruption with one option.
- 📦 **Vessel-draft gating** — auto-block Panama (15.2 m), Suez (20.1 m), Kiel
(7 m), Corinth (7.3 m) when the vessel exceeds the canal limit.
- 🛤️ **K-shortest alternatives** — `seaRouteAlternatives` returns the baseline
plus up to N realistic alternatives.
- 🧭 **Multi-leg waypoints** — `seaRouteMulti` for port rotations and itineraries.
- ⏱️ **ETA from speed** — `speedKnots` → `durationHours`.
- 🛠️ **Modern toolchain** — TypeScript 5, ESM + CJS dual build, types included,
Node 18+, zero peer deps.
## Quick examples
### Basic — shortest route
[code block omitted]
### With ETA and units
[code block omitted]
### Red Sea / Suez disruption — force Cape of Good Hope
[code block omitted]
### Vessel-aware — Ultra Large Container Ship
[code block omitted]
### Port codes (UN/LOCODE)
[code block omitted]
The ~1 600-port dataset lives behind the `searoute-ts/ports` subpath so the core
stays lean — importing it registers the resolver. You can also resolve codes
yourself:
[code block omitted]
Unknown codes throw `UnknownPortError`. See Port codes (#port-codes-unlocode-1) below for provenance.
#### Load the port dataset from a CDN instead of bundling it
Don't want to bundle the ~135 KB dataset? Fetch it at runtime with `loadPorts` —
the analog of `loadNetwork` (#fetch-the-network-from-a-url-instead-of-bundling-it-optional).
The dataset also ships as a raw `dist/ports.json`, so **jsDelivr/unpkg serve it
versioned for free**:
[code block omitted]
[code block omitted]
(`dist/ports.json` ships from the release that adds port codes onward — pin any
version at or after it for reproducibility.)
`loadPorts` registers the fetched dataset (so code strings resolve) and returns
it. It uses the global `fetch` (Node ≥18 / browsers); pass `{ fetch }` to override.
### Multi-leg / port rotation
[code block omitted]
### Alternative routes (Yen-style canal permutation)
[code block omitted]
### Fetch the network from a URL instead of bundling it (optional)
The network is bundled by default, so `seaRoute` works offline with zero setup.
If you'd rather **not** ship the ~1 MB network (e.g. to trim a browser bundle,
or to use an updated network without upgrading the package), fetch it at
runtime and pass it via the existing `network` option:
[code block omitted]
Only the fetch is async — `seaRoute` itself stays synchronous. `loadNetwork`
uses the global `fetch` (Node ≥18 and all browsers); pass `{ fetch }` to supply
your
```
