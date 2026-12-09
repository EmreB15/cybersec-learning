# Cybersecurity Training Dashboard
*Last updated: 2026-12-09 — Session 37. Two days running. New programme started: **hackgame**.*

---

## Pickup Here

> **Next session: [day he names]**
>
> **Open with a 2-minute tidy** of `projects/hackgame/game.py`: one name prompt instead of three, the missing `.` on the tamper message, indentation of the `except` bodies.
>
> **Then Act 2c: sign the save.** `hmac` is the new concept, and it gets taught directly. The acceptance list is locked in SPEC.md first. Then you attack your own signature: where does the key live?
>
> *Optional warm-up:* Bandit 18 → 19 (`.bashrc` logs you straight out).

---

## Head of Year

**Review #3, 2026-12-08: 🔴 RED.** Next review: **2026-12-22**.

1. **Four sessions of 30+ minutes by 12-22, never more than 7 days apart.** ✅ s36 ✅ s37
2. Pickup note ≤150 words, lapsed queue deleted. ✅ done 12-08
3. sectools private backup: declined. **hackgame lives in this repo, so it's backed up with every session commit.**

---

## Session 37 (2026-12-09): Bandit 17 → 18, then hackgame Acts 1, 2a, 2b

**~105 of 120 minutes.** Ended on a pass.

- **Bandit:** logged in as bandit17 with the key, then solved 17 → 18 with `diff`. bandit18's `Byebye !` is the next puzzle.
- **hackgame, his pick:** build your own game, cheat it, defend it, cheat the defence. Every target is his own.
  - **Act 1:** a playable terminal game from nothing in ~50 minutes, in 5 green steps: state dict, loop, random explore, rest and death, JSON save. Made `GOLD_TO_REST` a constant unprompted.
  - **Act 2a, cheat hunt:** 5 distinct finds, including **save-scumming** written up as a proper reproduction.
  - **Act 2b, validation:** all 11 frozen test saves pass with zero tracebacks. **His own predict-then-run test caught his `<` vs `<=` bug.**
- **What cost him:** `json.dump(f.write(...))`, two tools doing one job. The crashed attempt left an empty `save.json` in the wrong folder, which taught that `"w"` empties the file on open and that relative paths follow the working directory.

---

## Track Progress

| Track | Level | Status |
|---|---|---|
| Python | L2 (in progress) | Last active 2026-12-09: **hackgame** Acts 1–2b |
| Bash | L2 (in progress) | 1 of 2 script challenges done. **Increment 12 (`install.sh`)** is the gate, unspecified, and starts with drills. |
| Linux CLI (Bandit) | **level 17 solved** | at bandit18; 18 → 19 next |
| Concepts | Archived | Reinstatable |
| Scenarios | Locked | Unlocks on Python L2 + Bash L2 |

## Active Weak Points

| ID | Track | What | Retest |
|---|---|---|---|
| WP006 | bash | Script authoring, quoting / word splitting | No date. Tested by the next Bash build. |

## Builds

- **`hackgame`** (`projects/hackgame/`): Acts 1, 2a and 2b done. 2c (signing) next, then client/server on his own server, then a memory scanner.
- **`loginwatch`**: increment 11 complete, 136 tests across the suite. Increment 12 next, when he picks Bash.
- **`passcheck`**: finished, 88 tests. Nothing reopens unless he asks.
- **Coming, early 2027:** his cat-monitor sensor home lab.

---

## Checkpoints

- [x] Diagnostic · Bash L1 · Python L1 · Concepts L1 · two weak points mastered · 10+ archived write-ups
- [x] First L2 challenge · first multi-file program · first CLI · first test suite · first locked acceptance criterion
- [x] `passcheck` end to end · first Bash script · first no-hint Bash *(2026-10-20)*
- [x] **First service identified by version scan before sending a credential: Bandit 16, his own question** *(2026-12-08)*
- [x] **First game built from scratch and cheated by its own author** *(2026-12-09)*
- [x] Bandit 17
- [ ] Lab VM installed · Scenarios unlocked · all active tracks at Level 3

## Portfolio Stats

- Write-ups archived: **11** · Track challenges: **11.5** · CTF flags: **17** · **Bandit levels cleared: 18** (0 → 17)
- Sessions: **37** · Hours: **~40.75** · **Cross-track connections: 26**
- **Weekly summary (12-08):** 1.1 hours over 1 session in the past 7 days, first session after a 49-day gap.

## Lab Status

- Pop!_OS laptop · `sectools` at `~/sectools`, 136 tests, **no remote (backup declined 12-08)**
- `overthewire/` and `ctf-work/` are gitignored scratch. **`bandit17.key` lives there and must never be committed.**
- Bandit notes: [external/bandit-notes.md](external/bandit-notes.md) · CTF notes: [external/cylab-notes.md](external/cylab-notes.md)
