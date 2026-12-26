# 罗晨赫 · Chenhe Luo

**海南比勒费尔德应用科学大学（BiUH）软件工程在读** · **JHMUA-SRAS 2026 银牌（香港理工大学主办）** · [English Profile](README.md)

专注 **AI 工作流自动化**、**RAG 与大模型上下文性能优化**、**自动化测试（QA）与多模型评测**。位于中国海南（UTC+8），支持全球远程与弹性异步协作。

📧 [luochenhe2026@gmail.com](mailto:luochenhe2026@gmail.com) · 🔬 [ORCID: 0009-0002-9417-1814](https://orcid.org/0009-0002-9417-1814)

---

### 核心能力栈

| 方向 | 工具与已验证实践 |
|---|---|
| **AI 与工作流自动化** | n8n、Dify、Power Automate、AI Agent 编排（MCP / 多 Agent 流水线）、API/Webhook 集成 |
| **RAG 与大模型优化** | WeKnora（Docker/PostgreSQL/Redis/Neo4j）、重排与分块预算控制、SQLite 批查询索引优化、Prompt 缓存调优 |
| **边缘 AI 与数据分析** | Python（pandas / NumPy / Matplotlib / SQLite）、PyTorch、OpenVINO NPU 基准测试、Playwright |
| **云端运维与自动化 QA** | Linux 服务器、Docker / WSL2、Caddy（HTTPS/TLS）、回归与数值溯源质检、Watchdog 告警 |

---

### [01　🏆 热带作物病虫害边缘 AI 筛查引擎 · JHMUA-SRAS 2026 银牌](field-test/)

带领 5 人团队获香港理工大学计算机科学系主办的 **JHMUA-SRAS 2026 应用 AIoT 与智慧基础设施学生展示银牌**（苏港澳 200+ 参与者）。完成 **54 组 PyTorch 图像分类实验**（8,762 张叶片图 30 组退化对比 + 24 组苹果/葡萄跨域训练），揭示实验室均 >99% 准确率下田间排名反转；实测 **OpenVINO NPU 1.16–1.18 ms（~850 FPS，CPU ≤0.8%）**，搭建 123 项数值自动溯源质检流水线，已递交 **CNIPA 发明专利申请**（第一申请人，2026.11）并投稿 **ICWL-SETE 2026（Springer LNCS）**。

![田间准确率差值，苹果 +8.3，葡萄 −13.8 个百分点](field-test/gap.svg)

### [02　生产级 RAG 知识库与上下文引擎性能优化（提速 ~92%）](rag-optimization/)

在 WSL2 原生 Docker 部署 6 容器 **WeKnora** RAG 栈，入库 **449 份多语言资料**至 5 个知识库（4,546 德语分块、280 条音频原文对齐、68 页 OCR）并热绑定至 Open DeepTutor。定位并重构后端 SQLite N+1 瓶颈（批查询 + 覆盖索引 + LRU 缓存），将上下文构建耗时由 **2,732–2,947 ms 降至 167–228 ms（降幅 ~92%）**；通过中心窗口裁剪与重排预算（25.8k → 5.5k–6.5k 字符），Prompt Cache 命中率提升至 **88%–95.8%**。[运行中心窗口预算离线演示](rag-optimization/demo.py)。

### [03　从邮箱到日历：有状态云端自动化与 n8n / Dify 工作流](calendar-sync/)

将校园邮件解析、附件处理、Google 日历同步与飞书简报迁至腾讯云 Linux，实现状态去重、进程锁、改期/冲突校验与异常告警（单次云端全流程 **91 秒**验收）。同步基于 **n8n 与 Dify** 搭建三路分流、五字段结构化草稿与 13 项上线前质检用例的客服自动化原型。[查看离线状态核对演示](calendar-sync/demo.py)。

### [04　多引擎 AI 搜索可见度（GEO）与引用核验](search-audit/)

逐条核对豆包、DeepSeek、通义千问 15 份回答，分开统计正文推荐与仅引用提及；对照官方 API 与 C 端客户端 10 组结果发现首推一致率仅 **3/10**，并构建支持断点续跑的 Playwright 采集与自动评分规则。[查看匿名样本与判定演示](search-audit/demo.py)。

---

在仓库根目录使用 Python 3.10+ 即可零依赖运行全部三个离线示例：

```sh
python rag-optimization/demo.py
python calendar-sync/demo.py
python search-audit/demo.py
```
