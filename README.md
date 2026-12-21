# Chenhe Luo

Software engineering student in Hainan, China · [中文主页](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/README.zh-CN.md)

I build Python workflows for everyday tasks and test how AI systems behave outside the lab. I’m available for **remote automation, data analysis and QA work** for 10–20 hours a week (UTC+8).

### [01 &nbsp; From inbox to calendar](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/calendar-sync)

A forwarded notice should never create a second meeting. I built a workflow that reads mail and attachments, reconciles schedule changes in Google Calendar and sends a Feishu digest. The offline demo replays a duplicate, a reschedule, a conflict and a cancellation.

[Read the case](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/calendar-sync) · [Inspect the Python demo](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/calendar-sync/demo.py)

### [02 &nbsp; Does a citation count as a recommendation?](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/search-audit)

I reviewed **15 answers** from Doubao, DeepSeek and Qwen. One restaurant appeared in a source but never made the answer. I separated those signals and compared app rankings with API results in a second check.

[See an anonymized example](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/search-audit) · [Run the scoring rule](https://github.com/luochenhe2026-boop/luochenhe2026-boop/blob/main/search-audit/demo.py)

### [03 &nbsp; When the better model depends on the crop](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/field-test)

I ran **24 PyTorch training experiments**. Both classifiers exceeded 99% accuracy on lab images with standard training. In the field, their ranking reversed between crops.

![Field accuracy gap, ResNet-18 minus MobileNetV3-Small. Apple +8.3 and grape −13.8 percentage points.](https://raw.githubusercontent.com/luochenhe2026-boop/luochenhe2026-boop/main/field-test/gap.svg)

[Experiment design and limitations](https://github.com/luochenhe2026-boop/luochenhe2026-boop/tree/main/field-test)

---

**Try it locally** · Python 3.10+ · No accounts, API keys or packages required

```sh
git clone https://github.com/luochenhe2026-boop/luochenhe2026-boop.git
cd luochenhe2026-boop
python calendar-sync/demo.py
python search-audit/demo.py
```

The demos isolate two decisions from the original projects. The calendar uses fictional events and the search example uses anonymized observations.
