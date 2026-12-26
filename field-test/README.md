[Home](../README.md) · [中文主页](../README.zh-CN.md)

# Edge-AI Crop Disease Screening Engine — JHMUA-SRAS 2026 Silver Award

**Team Lead · Dec 2026 · PyTorch, OpenVINO, Python, Edge AI & Automated QA**

> 🏆 **Silver Award**, *JHMUA-SRAS 2026 Student Showcase in Applied AIoT & Smart Infrastructure* — hosted by the Department of Computing, **The Hong Kong Polytechnic University** (Dec 14–24, 2026; 200+ participants across Jiangsu, Hong Kong, and Macao).

## Overview & Key Outcomes

- **Award & IP**: Led a 5-member student team at BiUH to earn the JHMUA-SRAS 2026 Silver Award; filed a **CNIPA invention patent application** (lead contributor, Nov 12, 2026) on closed-loop image-quality control and latency-budgeted edge inference; submitted full paper to **ICWL-SETE 2026 (Springer LNCS)**.
- **Degradation & Domain-Shift Benchmarks (54 PyTorch CNN runs)**:
  - **30 real CNN degradation runs** on 8,762 leaf images: lab accuracy **98.8%–99.8%** collapsed to **19.4%–25.7%** under severe night/low-light degradation; closed-loop quality gating restored clean/degraded accuracy to **≥92.6%**, with field transfer on PlantDoc at **55.1%–61.3%** (0.0% early-blight miss rate).
  - **24 cross-domain apple/grape runs** (2 crops × 2 models × 2 training regimes × 3 random seeds) comparing ResNet-18 vs. MobileNetV3-Small.
- **Live Edge Inference (OpenVINO NPU)**: Verified **1.16–1.18 ms/frame (~848–861 FPS)** with **≤0.8% CPU load** across 64–512 px inputs (0.5% at 224 px) and P95 shared-budget latency of **90.3 ms** (0.0% over 100 ms budget vs. 63.9% over in the unbudgeted baseline).
- **Automated Verification Pipeline**: Engineered a reproducible Python verification and rendering pipeline enforcing **123/123 numerical traceability** against raw benchmark CSV/JSON logs and **10/10 automated QA gates**.

## Cross-Crop Model Ranking Reversal (24-Run Subset)

![ResNet-18 field accuracy relative to MobileNetV3-Small](gap.svg)

| Standard training (3-seed mean) | Lab accuracy, both models | Field accuracy difference¹ |
| --- | ---: | ---: |
| Apple | >99% | +8.3 pp |
| Grape | >99% | −13.8 pp |

¹ ResNet-18 minus MobileNetV3-Small in percentage points on field images.

**Engineering takeaway**: Lab accuracy >99% does not predict field winners. On field captures, ResNet-18 led on apple leaves (+8.3 pp) while MobileNetV3-Small led on grape leaves (−13.8 pp), proving that edge-AI deployment requires crop-specific field validation and input quality gating.

---

## 项目概要（中文）

带领 5 人团队完成热带作物病虫害边缘 AI 筛查原型，获香港理工大学计算机科学系主办的 **JHMUA-SRAS 2026 应用 AIoT 与智慧基础设施学生展示银牌**（苏港澳 200+ 参与者），并作为核心贡献者递交 **CNIPA 发明专利申请**（2026-11-12）及 **ICWL-SETE 2026（Springer LNCS）** 学术论文投稿。

- **54 组 PyTorch 实测**：涵盖 8,762 张叶片图 30 组退化实验（夜间极端退化由 98.8%–99.8% 骤降至 19.4%–25.7%，受控退化闭环恢复至 ≥92.6%）以及 24 组苹果/葡萄三随机种子跨域对比（如上图，田间表现发生排名反转）。
- **OpenVINO NPU 边缘推理**：实测 **1.16–1.18 ms（~848–861 FPS）**，CPU 占用 ≤0.8%，共享 100 ms 预算下 P95 延迟 **90.3 ms（0.0% 超时）**。
- **自动化质检闭环**：脚本化校验 123 项核心数值与原始日志/论文/专利的一致性（123/123 溯源通过）。

*This repository shares verified aggregate benchmarks only; raw datasets, model weights, and patent manuscripts are kept private.*
