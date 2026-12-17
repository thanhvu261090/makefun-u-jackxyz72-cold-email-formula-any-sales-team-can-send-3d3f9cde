[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/thanhvu261090/makefun-u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/thanhvu261090/makefun-u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

# Cold Email Formula Any Sales Team Can Send

A reusable cold email formula (896 characters, within the 1,000-character
limit) that works for any product: four subject-line variants, a
personalized opener, a two-line value + proof body, one low-friction call
to action, a referral P.S., and a day-3 follow-up. Fill the bracketed
blanks and send — no hype, no fake urgency, no "just checking in".

## Entry

```text
SUBJECTS (pick 1):
1. [Name], quick idea for [Company]
2. [Peer] cut [pain] by [metric] - relevant?
3. Saw [trigger] at [Company] - one question
4. [Result] without [cost/risk]?

Hi [Name] - saw [trigger: hiring / funding / launch] at [Company], especially [specific detail]. Teams like yours usually hit [pain] right after that, which is why I'm writing.

[Product] helps [team type] [outcome] without [cost/risk]. [Peer] used it to [result/metric] in [timeframe].

Worth a 15-min look Tue or Thu? I'll bring one idea tailored to [Company], not a pitch deck. If not, I'll close the loop.

- [Your name], [Title]

P.S. Not your area? A one-word reply with who owns [pain] at [Company] helps a lot.

FOLLOW-UP (day 3):
[Name], floating this up - happy to send a 2-line teardown of how [Peer] did it instead of a call. Reply "send" and it's yours. No reply = I'll assume timing's off and stop here.
```

## How to use

1. Pick the subject that matches your strongest signal: a named peer and
   metric, a fresh trigger event, or the result/risk trade-off.
2. Fill `[trigger]` and `[specific detail]` from something real (a hire, a
   launch, a post) — that one specific detail is what makes it personal.
3. Keep `[outcome]` and `[result/metric]` concrete and checkable; swap in
   any product, team type, and peer without changing the structure.
4. Send the follow-up on day 3 in the same thread; the one-word "send"
   reply and the polite breakup line keep the ask smaller than a call.

## Why it works

- **Relevance first:** the opener leads with the prospect's own trigger
  event, not the sender's product, so the first line earns the second.
- **Proof over claims:** one named peer plus one metric replaces adjectives.
- **One small ask:** a 15-minute look on two named days, with an explicit
  "close the loop" exit, is easier to answer than an open-ended meeting.
- **Portable:** every product-specific fact sits in a bracket, so the same
  skeleton works for software, services, or hardware without a rewrite.
- **Follow-up with value:** day 3 offers a teardown instead of repeating
  the pitch, and the breakup line respects a non-reply.

| Placeholder | Fill with |
| --- | --- |
| `[trigger]` | Hiring, funding, launch, expansion — something dated |
| `[specific detail]` | One fact only that company would recognize |
| `[pain]` | The cost that trigger usually creates |
| `[Peer]` / `[metric]` | A comparable customer and a checkable number |
| `[cost/risk]` | The objection buyers raise first (time, migration, budget) |

## Run

```bash
python3 -P -s main.py
```

Writes `entry.txt` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and
prints the same text. Standard library only.
