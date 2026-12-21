#!/usr/bin/env python3
"""Script check for a "What if..." video (Mark's what-if-videos format, long-form first).

  python3 check_script.py <topic folder>   # reads script.txt (+ timing.json if present)

FAIL = breaks a format rule. WARN = worth a second look.
  0. Long form (the product): pass --long (700-1400 words, ~5-10 min). 115-140 words only for an optional cutdown Mark asked for.
  1. Line 1 hooks with "you" inside the scenario, never a fact or history lesson.
  2. Escalation ladder: at least 3 turns (But/Then/Until/Except) that raise the stakes.
  3. At least 3 action beats the viewer can watch ("So you ..." / "Then you ...").
  4. Payoff ending that answers the title question; no CTA in the video itself.
  5. Science honesty: no invented statistics presented as fact (flag bare numbers/percents).
  6. Pacing from timing.json if present: voice starts <=0.12s, 2.6-3.8 words/s.
"""
import json, re, sys, pathlib

def main():
    long_form = "--long" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    folder = pathlib.Path(args[0])
    rows = [r.strip() for r in (folder / "script.txt").read_text().splitlines()]
    lines = [r for r in rows if r and not r.startswith("[")]
    res = []
    def rep(level, msg): res.append((level, msg))

    nw = sum(len(re.findall(r"[A-Za-z0-9']+", l)) for l in lines)
    lo, hi = (700, 1400) if long_form else (115, 140)
    rep("PASS" if lo <= nw <= hi else "FAIL", f"{nw} words (target {lo}-{hi})")

    first = lines[0]
    if re.search(r"\b(did you know|history|in the year|scientists say)\b", first, re.I):
        rep("FAIL", f"line 1 reads like a lecture, not a scenario: {first!r}")
    elif not re.search(r"\b(you|your)\b", first, re.I):
        rep("FAIL", f"line 1 has no 'you': put the viewer inside the what-if: {first!r}")
    else:
        rep("PASS", f"line 1 is a scenario hook: {first!r}")

    turns = [l for l in lines if re.match(r"^(but|then|until|except|suddenly)\b", l, re.I)]
    rep("PASS" if len(turns) >= 3 else "FAIL",
        f"{len(turns)} escalation turns (need 3+): " + " | ".join(turns))

    actions = [l for l in lines if re.match(r"^(so|then|now)\b.*\byou\b", l, re.I)]
    rep("PASS" if len(actions) >= 3 else "FAIL",
        f"{len(actions)} watchable action beats (need 3+)")

    last = lines[-1]
    if re.search(r"\b(subscribe|follow|comment|like and)\b", " ".join(lines[-2:]), re.I):
        rep("FAIL", "ending has a CTA; end on the payoff, not an ask")
    else:
        rep("PASS", f"ending pays off without CTA: {last!r}")

    stats = [l for l in lines if re.search(r"\b\d+(\.\d+)?\s*(percent|%)\b", l, re.I)]
    if stats:
        rep("WARN", "bare statistics need a real source in NOTES.md: " + " | ".join(stats))
    else:
        rep("PASS", "no unsourced statistics")

    tj = folder / "timing.json"
    if tj.exists() and not long_form:
        t = json.loads(tj.read_text())
        start = t.get("voice_start", t.get("start", 0))
        dur = t.get("duration", t.get("total", 0))
        if dur:
            rate = nw / dur
            rep("PASS" if start <= 0.12 else "FAIL", f"voice starts at {start:.2f}s (target <=0.12)")
            rep("PASS" if 2.6 <= rate <= 3.8 else "FAIL", f"{rate:.2f} words/s (target 2.6-3.8)")
    else:
        rep("INFO", "no timing.json yet: pacing unchecked")

    for level, msg in res:
        print(f"{level}  {msg}")
    fails = sum(1 for l, _ in res if l == "FAIL")
    print(f"\n{'FAILED' if fails else 'OK'}: {fails} fail, {sum(1 for l,_ in res if l=='WARN')} warn")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
