[Home](../README.md) · [中文主页](../README.zh-CN.md)

# 同一个三亚餐饮问题，三个 AI 平台引用了哪些来源？

**个人研究项目 · 2026 年 12 月 11 日 · AI 搜索可见度（GEO）**

如果一家餐厅只看自己在一个 AI 平台上的排名，可能错过什么？这次小样本研究比较了豆包、DeepSeek 和通义千问的推荐结果及引用来源。

## 设计

在三个平台分别新建对话，开启联网搜索，逐一输入相同的 5 个问题。每个组合只测一次，共 15 份回答。分别记录正文里的推荐顺序和来源面板里的引用条目。仅在引用中出现的餐厅，不算正文推荐。

## 一条可以复核的观察

原始提问为“**三亚吃海鲜去哪家明码标价不宰客推荐**”。下表用 A 和 B 代替两家餐厅名称，数字表示它们在各自回答正文里的顺序。

| 平台 | 餐厅 A | 餐厅 B | 引用条目 | 其中的抖音条目 |
|---|---:|---:|---:|---:|
| 豆包 | 第 1 | 未列出 | 12 | 10 |
| DeepSeek | 未列出 | 第 1 | 10 | 0 |
| 通义千问 | 第 4 | 第 1 | 10 | 4 |

餐厅 B 出现在豆包的引用资料中，但未进入正文推荐。简单搜索店名会把它误记为一次推荐。同一个问题下，三个平台的引用构成也不同。仅凭这次结果，无法判断某个渠道能否提高排名。

## 下一轮怎么验证

固定问题和采样条件，分时段重复测试。对每条回答单独标记“正文推荐、仅引用、负面提及、未出现”，保存可回查的片段。先判断同一平台的结果是否稳定，再讨论跨平台差异。若要评估内容修改效果，还需要独立的前后对照。

*数据来自该个人项目的首轮实测记录。引用条目按平台显示计数，可能包含同一商家的多条内容。*

---

# How do three AI search tools recommend restaurants in Sanya?

**Personal research project · December 11, 2026 · Generative engine optimization**

A restaurant can appear in a source that an AI tool cites without appearing in its recommendations. This pilot tested how much that distinction matters when measuring brand visibility.

## Method

Five dining questions were run once each in Doubao, DeepSeek and Qwen, for 15 responses. Each run started in a new conversation with web search enabled. The review tracked ranked suggestions in the answer separately from links in the sources panel.

## One worked example

The question asked where to find seafood in Sanya with transparent pricing and no overcharging. A and B are anonymized restaurants. Positions refer to the order in the answer.

| Platform | A | B | Sources listed | Douyin entries |
|---|---:|---:|---:|---:|
| Doubao | 1st | Absent | 12 | 10 |
| DeepSeek | Absent | 1st | 10 | 0 |
| Qwen | 4th | 1st | 10 | 4 |

Doubao cited material mentioning B but left it out of the recommendations. A keyword count across the entire page would have credited B with a recommendation it never received. The source mix also varied across platforms, but one run per question cannot establish why the rankings differed.

## Next test

Repeat the same prompts at different times. Save evidence for each classification, distinguishing recommendations, source-only appearances, negative mentions and absences. Measure variation within each platform before drawing comparisons across them.

*Source counts come from the first round of personal project notes. Multiple entries may refer to the same business.*


### Offline demo / 离线演示

Run `python search-audit/demo.py` from the repository root. [Source](demo.py) · This small reconstruction demonstrates the decision logic only. It makes no network calls.

在仓库根目录运行上述命令。示例仅复现关键判定逻辑，不连接外部服务。
