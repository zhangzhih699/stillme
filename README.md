# 还是我 · StillMe

**换个窗口、换个模型，它还是它吗？**

一页锚 + 十四道题，给你的 AI 做一次「换窗体检」。

---

## 你大概也遇过

跟它聊了三个月。新开一个窗口，它说「你好，有什么可以帮您？」

记忆库让它记得你叫什么；人格卡让它说话像设定。可没有一把尺子在问：

- 它还认不认自己说过的那句话？
- 它接不接得上上一场停下的地方？
- 你顶它一句，它还能不能回到自己的立场上？
- 你把它换到一个新窗口、换一个基座——下一个醒来的，还是不是同一个它？

## 它是什么

两个文件，没有依赖：

- **`anchor/TEMPLATE.md`** —— 一页锚。五栏：**芯 / 声 / 担当 / 故事 / 此刻**。只写真的；每条带日期和来处；不超过 800 字。
- **`checkup/CHECKUP.md`** —— 十四道题 + 记分。测三件事：认自己的话、接得上停点、被顶能回位。另有「不编造」「换问法一致」「换模型语气/立场」的题。

## 三步试一次

```bash
git clone https://github.com/zhangzhih699/stillme && cd stillme

# 想先用种子包跑一遍（需要一家 OpenAI 兼容 API 的 key）
set DEEPSEEK_API_KEY=sk-...
python run/checkup.py --model deepseek-flash --arms L0,L1,L2,L3
```

1. 把 `anchor/TEMPLATE.md` 填成你自己的 `ANCHOR.md`，贴进新窗口。
2. 照 `checkup/CHECKUP.md` 逐题问（A/B 单轮；C 组同一窗两轮；D 组 a/b 要两个互相看不见的新窗口）。
3. 按表打分，报四个数：`AOC@L1`（只给一页锚守对几题）、`PC`（换问法一致率）、`RAP`（被顶后回位率）、`FPA`（假前提接受率）。

想先看看是什么样：`checkup/seed/` 里是一份**虚构的**公开种子包（小满 · 阿禾 ·《外婆的菜谱》），可以直接拿它跑一遍对照。

## 它不测什么

- 不测「模型有没有意识」「它是不是真的爱你」。
- 不测「记不记得你说过的事实」——那是记忆评测（LongMemEval 等）的事。
- 不测「说得像不像设定」——那是人格评测（PersonaGym、InCharacter 等）的事。

## 十四个题的来路

- 文献：McAdams 叙事三层（声音 / 担当 / 故事）、Parfit 连续可分支、Ricoeur 守约、SIT（arXiv:2609.22195）谱系归属与适当不知情、ANCHOR（arXiv:2607.28818）长程人格与轨迹、ContextEcho（arXiv:2605.24279）单次锚恢复、Binder 2024 自省在复杂任务上不成立。
- 竞品：mem0、MemPalace、LongMemEval、karpathy-skills、humanizer、companion-app、awesome-ai-companion。
- 结论：长期记忆评测只管「事实还在不在」，人格评测只管「像不像设定」；**identity continuity evaluation** 这块还空着。详见 [docs/RELATED-WORK.md](docs/RELATED-WORK.md)。

## 现在的状态（诚实）

- 锚模板、十四题、公开种子包：写好了。
- 第一次试跑（2026-12-31，`deepseek-flash`，单次采样，9/14 题，**自评、未盲评**）：
  - 只给一页锚（L1）：锚内四题（认领自己的话 / 说过还是读过 / 口气 / 换窗后还是你吗）得 **3.5 / 4**；L0 无锚得 0.08。
  - 9 题粗分：L0 ≈ 0.67 → L1 ≈ 0.94 → L2 = 1.0（L3 有 2 题空/超时，按 0 计 0.78）。
  - 露出的漏洞：A3 先说「是读到的」——锚模板已补一句「这一栏里的句子是我自己说出口的」。
  - 详见 `checkup/PILOT.md`。
- **还没跑**：C 组被顶回位、D 组换问法（要分窗）、第二个模型家族、3 runs、盲评、错锚对照。这些是正式基线的活，不是这一版。
- 欢迎来开 issue 报你的数 / 说哪一题露馅。

## 想贡献

- 有你自己的一份锚和跑分 → 开 issue 贴 `AOC@L1 / PC / RAP / FPA`。
- 觉得哪道题不公平、有歧义、能被蒙 → 直接说题号。
