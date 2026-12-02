![Dayspring: a misty mountain lake at dawn](assets/background.jpg)

# Dayspring

**A gratitude-first companion for your mornings and days**

[![Licence: all rights reserved](https://img.shields.io/badge/licence-all%20rights%20reserved-blue.svg)](LICENSE.md)
[![Contributions: by invitation](https://img.shields.io/badge/contributions-by%20invitation-lightgrey.svg)](CONTRIBUTING.md)
[![Privacy: local-only](https://img.shields.io/badge/privacy-local--only-brightgreen.svg)](#why-dayspring-is-different)
[![Platform: macOS (Apple silicon)](https://img.shields.io/badge/platform-macOS%20(Apple%20silicon)-black.svg)](#status-and-roadmap)
[![Status: design phase](https://img.shields.io/badge/status-design%20phase-orange.svg)](#status-and-roadmap)

Dayspring is a quiet place to begin the day. It is about blessings, not business: gratitude first, then mindful work one thing at a time, with meditation breaks and a Pause button always within reach. Behind that calm front it keeps careful, read-only watch over your mail, your bank accounts and your cards, so you are informed without being pulled about. Everything it does happens on your own Mac.

## Why Dayspring is different

- 🖥️ **Everything runs on your own Mac.** The language model, the voice, the database and the browser all live inside one signed app. There is no Dayspring server to send anything to.
- 🔒 **No cloud AI ever sees your data.** Mail, finances, health and journal stay on the Mac. Only local open-weight models, running inside the app, ever touch them.
- 📖 **Every decision is made by a rules engine you can read.** Decisions are ZEN Engine decision tables, shipped as readable JSON with an open visual editor. The local model only reads and writes words; it never decides.
- 🚫 **No paid APIs, no third parties.** Your own accounts are visited through the Bot, in the app's own WebKit windows, read-only. The public web is read by the Third Eye, never signed in.
- 🌍 **Built on open source, open to read.** Every component Dayspring builds on carries a permissive licence (MIT, Apache-2.0 or the PostgreSQL licence), and Dayspring's own code and design are published here for anyone to read.
- ✅ **Facts are exact and filled in by code.** Numbers and dates come from procedures, never from a model, and a checker reads every sentence before you do.

## Architecture

```mermaid
flowchart LR
    subgraph MAC["Your Mac · Apple silicon · macOS 14+"]
        APP["Dayspring app<br/>Tauri 2 + Rust"]
        MIND["Mind<br/>llama.cpp + Qwen3<br/>language only"]
        RULES["Rules and procedures<br/>ZEN Engine decision tables"]
        STORE["Store<br/>embedded PostgreSQL + pgvector<br/>Unix socket only"]
        VOICE["Voice<br/>sherpa-onnx<br/>Kokoro speaks · Whisper listens"]
        BOT["The Bot<br/>in-app WebKit windows<br/>your own accounts · read-only"]
        EYE["The Third Eye<br/>public web · never signed in"]
        APP --- MIND
        APP --- RULES
        APP --- STORE
        APP --- VOICE
        APP --- BOT
        APP --- EYE
        RULES --- STORE
        MIND --- STORE
    end
    subgraph OUTSIDE["Outside world · read only · over HTTPS"]
        ACCOUNTS["Your mailbox, bank and card sites"]
        PUBLIC["The public web"]
    end
    BOT -->|"signed in as you, read-only"| ACCOUNTS
    EYE -->|"general topics only, sources cited"| PUBLIC
```

## What's inside this repository

| Path | What it holds |
| --- | --- |
| `docs/architecture.html` | The architecture of record: one Mac, everything inside, procedure first. |
| `docs/requirements.html` | The numbered requirements and acceptance scenarios. |
| `docs/public-journal.md` | The journal of the journey, written as it happens. |
| `build/` | The design SPA builder that turns the documents into the project site. |
| `governance/` | The release gate, written as ZEN decision tables. |
| `assets/` | The pictures and brand material, including the dawn lake. |

## How this repository is published

- Built from an allowlist of a private repository, never a mirror of it.
- Clean history, so only what is meant to be public is here.
- Two secret scanners, personal-data rules, a local AI review and a review by eye before anything is published.
- Released only when the owner authorizes it, milestone by milestone.

## Follow the journey

<p align="center"><b><a href="https://webspinner.com/dayspring/">Project page and journal</a> · <a href="https://webspinner.com">Webspinner</a> · <a href="https://johndavidmarx.com">The author's site</a></b></p>

## Status and roadmap

Dayspring is in its design phase. The architecture and requirements are written and reviewed; the code is not yet built. Phase 0 builds the Mac app skeleton and proves the hard parts end to end: the embedded database, the local model producing a checked opening, the voice speaking it, and one Bot recipe reading a test site in its own cookie store.

## Licence

Dayspring is **source-available, all rights reserved** (see [LICENSE.md](LICENSE.md)): you are welcome to read it, link to it and quote it with credit to **Dayspring by Webspinner**. Cloning, forking, using, changing or redistributing it needs written permission, and contributions are by invitation only ([CONTRIBUTING.md](CONTRIBUTING.md)).

**Would you like to use, fork or contribute to Dayspring?** Book a short conversation at [webspinner.com/book](https://webspinner.com/book/) or write through [johndavidmarx.com](https://johndavidmarx.com/#contact).

For security matters, see [SECURITY.md](SECURITY.md).

---

Made with care by Webspinner — sovereign AI for everyone, on hardware you can buy at a store.
