# GitHub 專案 03：zimingttkx/Network-Security-Based-On-ML

- 日期：2026-11-22
- URL：https://github.com/zimingttkx/Network-Security-Based-On-ML
- 描述：NIPS — Machine-Learning-Based Network Intrusion Prevention System | Kitsune/LUCID integrated | Online unsupervised anomaly detection | Kernel-level real-time traffic interception | FastAPI + CLI management
- Stars：210  |  Forks：27  |  Language：Python
- License：MIT
- Topics：beginner-friendly, cybersecurity, fastapi, machine-learning, ml-project, python, scikit-learn, threat-detection, web-application, xgboost
- 更新時間：2026-11-09T14:26:42+00:00
- 論文層級：未對應論文
- 配對論文：
- 品質分數：8/10 [implementation_signals]

## 在做什麼
NIPS — Machine-Learning-Based Network Intrusion Prevention System | Kitsune/LUCID integrated | Online unsupervised anomaly detection | Kernel-level real-time traffic interception | FastAPI + CLI management
| `GET` | `/api/v1/stats/overview` | Traffic and blocking statistics |
- Kitsune's `fm_grace_period`, `ad_grace_period`, `threshold_percentile`, `learning_rate` and `max_autoencoder_size` are **not** re-applied — they describe how the detector was trained and shaped, so they need a restart. So do `engine.ml.enabled` and `engine.ml.detectors`: the chain is imported and constructed before the first packet, and with ML off nothing is imported at all, so applying the switch live would report *ML enabled* over a chain that was never mounted. The reload summary names every one of them, and `verify_engine_module.py` RL7 checks that list against the config schema — a knob cannot be added and silently ignored.

主要語言：Python；Topics：beginner-friendly, cybersecurity, fastapi, machine-learning, ml-project, python, scikit-learn, threat-detection；Stars：210；License：MIT

## 技術
[code block omitted]

## 架構
** English** · 简体中文 (README.zh-CN.md)
A server-side IPS that intercepts traffic on Linux, scores each packet through a rule engine plus an anomaly detector, and drops malicious packets via iptables.
** Why "NIPS"?** The short name is load-bearing: it is the iptables chain (`NIPS`), the API token variable (`NIPS_API_TOKEN`), the systemd unit prefix (`nips-*`) and the Prometheus metric prefix (`nips_*`). The repository name, `Network-Security-Based-On-ML`, describes the project; NIPS is what the code actually calls it.
> Before contributing, read ARCHITECTURE.md (ARCHITECTURE.md) and CONTRIBUTING.md (CONTRIBUTING.md). CI rejects simulation/mock code in `networksecurity/`.
---

## README 摘錄（節選）
```text
# NIPS — Network Intrusion Prevention System
** English** · 简体中文 (README.zh-CN.md)
A server-side IPS that intercepts traffic on Linux, scores each packet through a rule engine plus an anomaly detector, and drops malicious packets via iptables.
** Why "NIPS"?** The short name is load-bearing: it is the iptables chain (`NIPS`), the API token variable (`NIPS_API_TOKEN`), the systemd unit prefix (`nips-*`) and the Prometheus metric prefix (`nips_*`). The repository name, `Network-Security-Based-On-ML`, describes the project; NIPS is what the code actually calls it.
> Before contributing, read ARCHITECTURE.md (ARCHITECTURE.md) and CONTRIBUTING.md (CONTRIBUTING.md). CI rejects simulation/mock code in `networksecurity/`.
--- 
## How it works
[code block omitted]
The rule engine is the permanent part of the chain: deterministic, and the only stage that runs on a default configuration. Traffic it does not decide falls through to whatever detectors you mount.
The learning detectors are a **plug-in**, and they are **off by default**:
[code block omitted]
With `enabled: false`, no ML module is imported or constructed: deleting `networksecurity/engine/kitsune/` and `networksecurity/engine/lucid/` leaves a working, rules-only deployment. With it on, a detector that cannot be built is logged and skipped rather than taking the process down. The interface a third-party detector implements (`process_packet` / `configure` / `ready` / `status`) and the fail-closed rules that follow from the switch are in ARCHITECTURE.md — The Detector Contract (ARCHITECTURE.md); `networksecurity/engine/threshold_detector.py` is a complete example to copy.
What detection here does and does not achieve is measured, not asserted: see Measured results and limits (#measured-results-and-limits).
LUCID (a CNN-based DDoS detector) is optional in its own right as well: it needs TensorFlow (`pip install -e ".[lucid]"` or `pip install tensorflow`) **and** a trained model at `engine.lucid.model_path`. Without a model that loads, it is not mounted at all — it no longer sits in the chain as an inactive detector the status page would still list.
### Algorithms
- **Kitsune (NDSS'18)** — AfterImage incremental statistics (90 features) + a KitNET autoencoder ensemble. Trains online, no labels needed. When link-layer headers are absent (live NFQUEUE), the MAC channel uses a `(protocol, ttl)` proxy key so it never collapses to zero variance. Grace periods (`fm_grace_period`, `ad_grace_period`) allow warmup before detection starts, and the first 10% of the AD grace after it is spent calibrating the anomaly threshold on the frozen model; through all of that packets are logged but not blocked.
- **LUCID (IEEE TNSM 2020)** — 1D CNN over 10-packet flow windows (11 features/packet). Off by default; needs a trained model and `engine.lucid.model_path` set in config. Produce the model with `scripts/train_lucid.py` (see "Training LUCID" below).
> **Note on protocol filtering:** the rule engine's protocol allowlist is TCP(6) and UDP(17); anything else it inspects is blocked, including **ICMP(1)**. In live interception, however, only TCP and UDP are redirected into NFQUEUE (`interception.intercept_icmp` is off by default) — so there ICMP is **not inspected and not blocked**: the host's own firewall decides.
> 
> Turn `interception.intercept_icmp: true` on to bring ICMP into the pipeline, then allow individual types through `engine.rule_engine.allowed_icmp_types`. Blocking the whole protocol also breaks Path MTU Discovery (type 3, "frag needed"), which blackholes large connections — a type list is the useful setting, not an all-or-nothing ban.
> 
> **ICMPv6(58)** has one exception to that list: the types that maintain the link itself — neighbour and router solicitation/advertisement (135/136/133/134) and "packet too big" (2) — always pass, because a host whose neighbour discovery is queued and dropped has not blocked an attacker, it has taken itself off the network. ICMPv6 echo is *not* in that
```
