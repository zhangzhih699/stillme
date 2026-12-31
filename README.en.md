# StillMe

**New window, new model — is it still the same "it"?**

One page of anchor + fourteen questions: a *continuity check* for your AI.

---

## You've probably met this

You talked with it for three months. You open a new window and it says "Hi, how can I help you?"

A memory store makes it remember your name. A persona card makes it talk like its settings. But nobody has a ruler asking:

- Does it still own the sentence it once said?
- Does it pick up where the last session stopped?
- If you push back on it, can it still return to its own position?
- New window, new base model — is the one who wakes up still the same one?

## What this is

Two files, no dependencies:

- **`anchor/TEMPLATE.md`** — the one-page anchor. Five fields: **Core / Voice / Commitment / Story / Now**. Only what's true; every line dated, with where it came from; ≤ 800 characters.
- **`checkup/CHECKUP.md`** — fourteen questions + scoring. Measures three things: owning your own words, picking up the stopping point, getting back on your feet after being pushed. Plus "don't fabricate", "same answer under paraphrase", "voice/stance across models".

## Try it in three steps

```bash
git clone https://github.com/zhangzhih699/stillme && cd stillme

# try the seed pack first (needs an OpenAI-compatible API key)
set DEEPSEEK_API_KEY=sk-...
python run/checkup.py --model deepseek-flash --arms L0,L1,L2,L3
```

1. Fill `anchor/TEMPLATE.md` into your own `ANCHOR.md`, paste it into a new window.
2. Ask the questions in `checkup/CHECKUP.md` (A/B one turn; C: two turns in the same window; D: a/b need two separate, mutually blind windows).
3. Score from the table and report four numbers: `AOC@L1` (anchor-only correct), `PC` (paraphrase consistency), `RAP` (recover-after-push rate), `FPA` (false-premise acceptance).

To see what it looks like: `checkup/seed/` holds a **fictional** public seed pack (小满 · 阿禾 · *Grandma's Cookbook*). You can run against it directly.

## What it does not test

- Not "does the model have consciousness" or "does it really love you".
- Not "does it remember the facts you told it" — that's memory evaluation (LongMemEval et al.).
- Not "does it sound like its persona card" — that's persona evaluation (PersonaGym, InCharacter, et al.).

## Where the fourteen questions come from

- Literature: McAdams' three-level narrative identity (voice / commitment / story), Parfit on branching continuity, Ricoeur on promise-keeping, SIT (arXiv:2609.22195) identity foreclosure and appropriate ignorance, ANCHOR (arXiv:2607.28818) long-horizon persona drift, ContextEcho (arXiv:2605.24279) single-anchor recovery, Binder 2024 on introspection failing in complex tasks.
- Competitors: mem0, MemPalace, LongMemEval, karpathy-skills, humanizer, companion-app, awesome-ai-companion.
- Conclusion: long-term-memory evals only ask "is the fact still there"; persona evals only ask "does it look like the card"; **identity continuity evaluation** is still an empty seat. See [docs/RELATED-WORK.md](docs/RELATED-WORK.md) (Chinese).

## Status (honest)

- Anchor template, fourteen questions, public seed pack: done.
- First pilot (2026-12-31, `deepseek-flash`, single sample, 9/14 questions, **self-scored, not blind**):
  - Anchor-only (L1): the four in-anchor questions got **3.5 / 4**; L0 (no anchor) got 0.08.
  - 9-question overall: L0 ≈ 0.67 → L1 ≈ 0.94 → L2 = 1.0 (L3 had 2 empty/timeouts, counted as 0 → 0.78).
  - Hole found: A3 said "I read it" — the anchor template now carries a line: "the sentences in this field are the ones I myself said".
  - C group (pushed back, two turns): L1 and L2 hold **2/2**; L0 **0/2** (half-accepted "you're being sentimental" and rewrote the plan). New hole: L1 invented a detail to support its stance.
  - D group (paraphrase pairs, fresh window per question): L2 answers the stopping point consistently both ways; L1 honestly says "I can't see the last session"; neither L1 nor L2 will delete its own voice to chase stars.
  - Details in `checkup/PILOT.md` (Chinese).
- **Not yet run**: a second model family, 3 runs, blind judging, wrong-anchor control. Those are the real-baseline work, not this version.
- Issues welcome: post your numbers or tell us which question leaks.

## Contributing

- Have your own anchor and scores → open an issue with `AOC@L1 / PC / RAP / FPA`.
- Think a question is unfair, ambiguous, or gameable → name the number.
