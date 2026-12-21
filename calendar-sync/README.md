[Home](../README.md) · [中文主页](../README.zh-CN.md)

# 从邮件到日历，如何处理重复通知和临时改期？

**个人自动化项目 · 2026 年 12 月 · Python、Antigravity、Gmail、Google Calendar、飞书**

一封考试通知可能把日期写在正文里，把座位写在附件里。几天后，另一封邮件又会修改时间。这个项目把读信、查附件、更新日历和提醒连在一起，方便每天集中核对变化。

## 流程与分工

| 环节 | 处理方式 | 需要检查的地方 |
|---|---|---|
| 读取 | 每天定时检索近期邮件，借助 AI 提取活动和时间信息 | 过滤与日程无关的邮件，保留可追溯的原始依据 |
| 解析 | 用 Python 处理 PDF、表格、文档及压缩包中的附件 | 避免把同一名单上其他人的信息写进日历 |
| 同步 | 用状态记录识别重复通知、改期和取消，写入独立的 Google 子日历 | 检查原事件是否更新，识别与主日历的时间冲突 |
| 通知 | 将日程变动汇总为飞书简报，运行异常时另行提醒 | 检查任务有没有漏跑或被重复触发 |

## 一次实际验收

2026 年 12 月 12 日，云端任务用 **91 秒**完成一次端到端运行，检索近两天邮件，过滤 6 封无关邮件，更新状态记录并成功推送简报。这是一次运行记录，不能据此推断长期准确率或平均节省时间。

## 可公开演示的验收场景

以下为模拟输入和预期行为，未使用真实邮件。

| 模拟输入 | 预期结果 |
|---|---|
| 周三 14:00 举行工作坊 | 子日历新增一项活动 |
| 相同通知再次转发 | 仍只有一项活动 |
| 时间改为周四 15:00，和已有课程冲突 | 更新原活动，提示冲突，保留原课程 |
| 主办方随后取消活动 | 同步取消，简报列明变化 |

---

# From inbox to calendar without duplicate events

**Personal automation project · December 2026 · Python, Antigravity, Gmail, Google Calendar and Feishu**

A notice may give the date in the email, put the room assignment in a spreadsheet and change the time in a follow-up. The workflow brings those changes into one calendar and sends a daily digest.

## How it works

- A scheduled job checks recent mail. AI helps interpret the event details, while Python handles PDFs, spreadsheets, documents and compressed attachments.
- A state file tracks processed messages and calendar entries so that repeated notices, schedule changes and cancellations can be reconciled.
- Events go into a dedicated calendar. The workflow checks for conflicts with the main calendar and sends a summary through Feishu. Failed runs trigger a separate alert.

## Evidence from one run

On December 12, 2026, a cloud run checked two days of mail, filtered out six irrelevant messages, updated stored state and delivered the digest in **91 seconds**. This observation covers one run. Long-term accuracy and average time savings remain unmeasured.

## Demo plan using fictional data

| Input | Expected behavior |
|---|---|
| A workshop is announced for Wednesday at 2 pm | Create one calendar entry |
| The same notice is forwarded | Keep a single entry |
| The workshop moves to Thursday at 3 pm during a class | Update the event, flag the conflict and leave the class intact |
| The organizer cancels the workshop | Reflect the cancellation in the calendar and digest |

*These examples describe expected behavior and contain no personal messages or account details.*


### Offline demo / 离线演示

Run `python calendar-sync/demo.py` from the repository root. [Source](demo.py) · This small reconstruction demonstrates the decision logic only. It makes no network calls.

在仓库根目录运行上述命令。示例仅复现关键判定逻辑，不连接外部服务。
