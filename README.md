# Chenhe Luo

**B.Sc. Software Engineering @ BiUH** · **Silver Award, JHMUA-SRAS 2026 (The Hong Kong Polytechnic University)** · [中文主页](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/README.zh-CN.md)

I build **AI workflow automations**, optimize **RAG & LLM context pipelines**, and design **reproducible evaluation & QA systems**. Available for **global remote work (UTC+8, flexible async schedule)** across AI automation, RAG/LLM evaluation, QA engineering, data analysis, and Python/Linux operations.

📧 [luochenhe2026@gmail.com](mailto:luochenhe2026@gmail.com) · 🔬 [ORCID: 0009-0002-9417-1814](https://orcid.org/0009-0002-9417-1814)

---

### Core Stack & Capabilities

| Area | Tools & Verified Practice |
|---|---|
| **AI & Workflow Automation** | n8n, Dify, Power Automate, AI Agent Orchestration (MCP, Multi-Agent Pipelines), Webhook/API Integration |
| **RAG & LLM Optimization** | WeKnora (Docker/PostgreSQL/Redis/Neo4j), Rerank & Chunk Budgeting, SQLite Batch/Index Optimization, Prompt Caching |
| **Edge AI & Data Engineering** | Python (`pandas`, `NumPy`, `Matplotlib`, `SQLite`), PyTorch, OpenVINO NPU Benchmarking, Playwright |
| **Cloud Ops & Automated QA** | Linux VPS, Docker / WSL2, Caddy (HTTPS/TLS), Regression & Traceability QA, Cron/Watchdog Alerting |

---

### [01 &nbsp; 🏆 Edge-AI Crop Disease Screening Engine — JHMUA-SRAS 2026 Silver Award](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/field-test)

Led a 5-member team to win the **Silver Award** among 200+ participants at **JHMUA-SRAS 2026** (Dept. of Computing, The Hong Kong Polytechnic University). Executed **54 PyTorch CNN runs** (30 degradation benchmarks on 8,762 leaf images + 24 cross-domain apple/grape runs), revealing crop-dependent field accuracy reversals despite >99% lab accuracy. Benchmarked live **OpenVINO NPU** inference at **1.16–1.18 ms (~850 FPS, ≤0.8% CPU)**, built a 123-metric automated QA pipeline, filed a **CNIPA invention patent** (lead contributor, Nov 2026), and submitted a full paper to **ICWL-SETE 2026 (Springer LNCS)**.

![Field accuracy gap, ResNet-18 minus MobileNetV3-Small. Apple +8.3 and grape −13.8 percentage points.](https://raw.githubusercontent.com/luochenhe2026-boop/luochenhe2026-boop/main/field-test/gap.svg)

[Read the full benchmark & award notes](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/field-test)

### [02 &nbsp; Production RAG & Context-Engine Latency Optimization (−92%)](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/rag-optimization)

Deployed a 6-container **WeKnora** RAG stack indexing **449 multilingual documents** across 5 collections (4,546 German chunks, 280 audio-transcript alignments, 68-page OCR) integrated with Open DeepTutor. Eliminated SQLite N+1 bottlenecks with batch queries, covering indexes, and LRU caching—slashing context-build latency from **2,732–2,947 ms down to 167–228 ms (~92% reduction)**—and engineered centered-window chunk budgeting (25.8k → 5.5k–6.5k chars) to push prompt cache hit rates to **88%–95.8%**.

[Architecture & benchmark breakdown](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/rag-optimization) · [Run the centered-window budget demo](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/rag-optimization/demo.py)

### [03 &nbsp; From Inbox to Calendar — Stateful Cloud Workflow Automation](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/calendar-sync)

A forwarded notice should never create a duplicate meeting. Migrated an automated workflow (Power Automate, Python, Google Calendar API, Feishu alerts) to **Tencent Cloud Linux** with state deduplication, process locking, reschedule/conflict checks, and failure notifications (verified end-to-end in **91 s**). Alongside this, built an **n8n & Dify** customer-support automation prototype with 3-way intent routing, 5-field structured drafting, and a 13-case QA suite.

[Read the case](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/calendar-sync) · [Inspect the Python demo](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/calendar-sync/demo.py)

### [04 &nbsp; Multi-LLM Search Visibility (GEO) & Citation Audit](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/search-audit)

Audited **15 answers** across Doubao, DeepSeek, and Qwen, separating direct recommendations from source-only citations to avoid inflated brand-visibility counts. Compared official search APIs against consumer-app outputs across 10 paired tests, uncovering only **3/10 top-rank agreement**, and built a resumable **Playwright** collection and scoring pipeline.

[See the anonymized audit](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/search-audit) · [Run the scoring rule](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/search-audit/demo.py)

---

**Try the offline demos locally** · Python 3.10+ · Zero accounts, API keys, or third-party packages required

```sh
git clone https://github.com/luochenhe2026-boop/luochenhe2026-boop.git
cd luochenhe2026-boop
python rag-optimization/demo.py
python calendar-sync/demo.py
python search-audit/demo.py
```

*All offline demos isolate core engineering logic using synthetic/anonymized inputs and make zero network calls.*
