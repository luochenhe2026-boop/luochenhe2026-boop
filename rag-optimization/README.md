[Home](../README.md) · [中文主页](../README.zh-CN.md)

# Production RAG & Context-Engine Latency Optimization

**Personal AI Systems Engineering · Oct – Dec 2026 · WeKnora, Docker/WSL2, Python, SQLite, Reranking & Prompt Caching**

## Problem Statement

Connecting a multi-collection RAG backend (**WeKnora**, 6 Docker containers including PostgreSQL, Redis, and Neo4j; **449 multilingual documents** across 5 collections) to an interactive LLM tutor (**Open DeepTutor**) exposed two production bottlenecks in long-running sessions (220+ messages):

1. **Local Pre-LLM Bottleneck**: Context assembly took **2,732–2,947 ms** (total pre-LLM **3,643–3,888 ms**) due to 123 sequential SQLite N+1 queries, repeated tokenization, and re-scanning old image attachments on every turn.
2. **RAG Context Bloat & Cache Thrashing**: Default parent-chunk expansion (`parent_chunk_size=4096`, `rerank_top_k=10`) injected **21.7k–28.3k chars** per call, triggering context truncation, tool-call misses, and prompt cache drops down to ~42%.

## Engineering Changes & Measured Results

| Optimization Layer | Root Cause Fixed | Verified Before → After |
|---|---|---|
| **SQLite Batch + Index + LRU** | 123 N+1 queries & unindexed session scans | Context build: **2,732–2,947 ms → 167–228 ms (~−92%)**; steady-state pre-LLM: **−3.4 to −3.7 s** |
| **Prior-Image Windowing** | Re-collecting all historical turn images | Image attachment scan: **911–941 ms → 8.9–13.6 ms** (scoped to last 3 user turns) |
| **Centered-Window RAG Budget** | 4,096-char parent-chunk bloat across 5 KBs | Single RAG payload: **25,870 → 5,500–6,500 chars** (max 5 chunks, line-aligned around matched span) |
| **Retrieval Thresholds & Tool Hygiene** | `rerank_top_k=10, threshold=0.20` + 7 idle tools | Tuned to `top_k=5, threshold=0.30`; prompt cache hit rate **88%–95.8%**, **100% (3/3 & 5/5)** single-shot tool accuracy |

## Multilingual Knowledge Base Ingestion

- **5 Production Collections (449 docs)**: Mathematics (393), Programming/Python (22), AI Fundamentals (16), Professional Field (9), and German A1 (9 textbooks & official transcripts, **4,546 chunks**).
- **Cost & Noise Discipline**: Matched **280 German audio clips** directly to existing official transcripts to avoid redundant ASR; ran OCR on a 68-page scanned workbook; disabled unnecessary VLM/graph extraction on text-first retrieval collections.

---

## 生产级 RAG 与上下文引擎性能优化（中文概要）

在 WSL2 原生 Docker 环境下部署 6 容器 **WeKnora** RAG 检索栈（449 份多语言文档 / 5 个生产知识库，含 4,546 德语分块、280 条音频原文对齐与 68 页扫描件 OCR）并接入 Open DeepTutor。针对长对话下的延迟与截断问题完成三项核心改造：

1. **SQLite 批查询 + 覆盖索引 + LRU 缓存**：消除 123 次 N+1 查询，上下文构建耗时由 **2,732–2,947 ms 降至 167–228 ms（降幅 ~92%）**，稳态 Pre-LLM 提速 **3.4–3.7 s**；历史图片采集限定最近 3 轮，耗时由 **911–941 ms 降至 8.9–13.6 ms**。
2. **中心窗口分块预算与重排调优**：围绕命中片段按换行边界对称裁剪，将单次 RAG 注入由 **25.8k 压缩至 5.5k–6.5k 字符**，同时将重排收紧为 `top_k=5, threshold=0.30`。
3. **缓存与工具命中验证**：长对话跨轮 Prompt Cache 命中率稳定在 **88%–95.8%**，实测核心工具单轮一次命中率 100%。

### Offline Demo / 离线演示

Run `python rag-optimization/demo.py` from the repository root to verify the line-aligned centered-window budgeting algorithm with zero external dependencies.
