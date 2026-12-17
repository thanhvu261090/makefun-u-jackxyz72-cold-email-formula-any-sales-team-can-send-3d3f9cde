import os

ENTRY = """SUBJECTS (pick 1):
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
[Name], floating this up - happy to send a 2-line teardown of how [Peer] did it instead of a call. Reply "send" and it's yours. No reply = I'll assume timing's off and stop here."""


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
