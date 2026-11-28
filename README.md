# ⚔️ KonQuiz — Architecture & Open-Core Showcase

**KonQuiz** is a real-time 3-player strategy-trivia game built as a **Telegram Mini App** with cross-play Windows desktop launchers (<1 MB) and non-custodial **TON Connect** integration.

- 🎮 **Play Live in Telegram:** [@conquizztador_bot](https://t.me/conquizztador_bot) (`RU / EN`)
- 🌐 **Web Stand:** [game.synndicate.ru](https://game.synndicate.ru/)
- 📖 **Engineering Deep-Dive (SyNNdicate Blog):** [synndicate.ru/blog/konquiz-telegram-mini-app-ton](https://synndicate.ru/blog/konquiz-telegram-mini-app-ton/)

![KonQuiz World Empires & TON Connect](assets/world_empires.jpg)

---

## 🏛 Why Open-Core? (Fair-Play & Tournament Security)

KonQuiz hosts competitive seasonal tournaments with real **TON** prize pools (including the **New Year Cup — Jan 1, 2027** with a **$777+ in TON** prize pool & 10% charity pledge).

To guarantee **zero automated answer-scraping** and protect proprietary visual/audio assets, the production server, commercial shop, and **830+ verified bilingual question bank** are maintained in our private `KonQuiz-Core` repository.

This public repository provides the **open-source MIT reference modules** discussed in our engineering articles:

| Module | What it demonstrates |
|---|---|
| [`showcase/actor_demo.py`](showcase/actor_demo.py) | **Lock-free Single-Actor FSM** on `asyncio.Queue`: server-timestamp tie-breaking and token-invalidated phase timers without mutex races. |
| [`showcase/ton_boc.py`](showcase/ton_boc.py) | **Zero-SDK TVM Bag-of-Cells (`b5ee9c72` + `CRC-32C`)** in 25 lines of pure Python stdlib for TON Connect transaction memos. |
| [`showcase/map_projection_demo.py`](showcase/map_projection_demo.py) | **Non-linear mobile cartography**: Sarkar–Brown continuous fisheye lens + monotonic Atlantic/Pacific compression for 9:16 screens. |

> **For Grant Committees & Technical Auditors (TON Foundation):** Read-only access to the full private `KonQuiz-Core` repository is available upon request via [@SynndicateAI](https://t.me/SynndicateAI) or `dengel88@gmail.com`.

---

## ⚙️ Production System Highlights

1. **Zero-Trust Server Arbitration (`Python 3.12 + FastAPI + PostgreSQL 16 + Redis 7`):**
   - Clients never receive `correct_answer`, `difficulty`, or `fact` prior to the `REVEAL` state.
   - Strict **Server-Side Anti-Pay-to-Win**: tactical hints are hard-disabled by the state machine on single-tower citadel sieges and final tiebreakers.
2. **Instant Cold Start (`ES Modules + SVG + Web Audio API`):**
   - Zero heavy WebGL game engines or megabyte JS bundles.
   - Smooth 60 FPS SVG viewport camera (`<feGaussianBlur>` suspension during `requestAnimationFrame` pans) + Heroes III-inspired **Stronghold** cosmetic progression visible to all rivals on the battle map.
3. **Resilient Mobile WebSocket Transport:**
   - Survives Wi-Fi ↔ LTE switches and Telegram backgrounding via `15s` application heartbeats, `6.5s` `CONNECTING` blackhole watchdogs, and sticky room session recovery.
4. **Sub-1 MB Native Desktop Clients (`Win32 + Edge WebView2`):**
   - Standalone C# launchers (~937 KB) for **Steam** (crypto-free build compliant with Steamworks rules) and **Epic Games Store** sharing one global matchmaking pool via HMAC-signed tokens.

![KonQuiz Mobile Interface](assets/mobile_triptych.jpg)

---

## 🧪 Run the Reference Modules Locally

Requires only Python 3.10+ standard library:

```bash
python showcase/ton_boc.py
python showcase/actor_demo.py
python showcase/map_projection_demo.py
```

---

Built by **[SyNNdicate Studio](https://synndicate.ru/)** · Telegram Channel: [@SynndicateHQ](https://t.me/SynndicateHQ)
