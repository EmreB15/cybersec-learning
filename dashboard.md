# Cybersecurity Training Dashboard
*Last updated: 2026-12-11 — Session 39. Four days running. Light night: hackgame shop build, passed.*

---

## Pickup Here

> **Next session: day not named.** Head-of-year review #4 is due **12-22**. The target of four sessions has been **met** (s36–s39).
>
> **His pick of:**
> - **hackgame Act 2c, signing the save (`hmac`).** It's a new concept, so save it for a fresh day. The shop gives it a real motive: a gold-999 save now *buys* a sword. Open by logging and fixing the bool cheat (`isinstance(True, int)` is `True`).
> - **Bandit 18 → 19 onward.** The 7-day push triggers on 12-16.
> - **Bash track (untouched since 10-20):** loginwatch increment 12, `install.sh`, drills first.
>
> *Still deferred: the Transformation retention check.*

---

## Head of Year

**Review #3, 2026-12-08: 🔴 RED.** Next review: **2026-12-22**.

1. **Four sessions of 30+ minutes by 12-22, never more than 7 days apart.** ✅ s36 ✅ s37 ✅ s38 ✅ s39 (**met**)
2. Pickup note ≤150 words, lapsed queue deleted. ✅ done 12-08
3. sectools private backup: declined. **hackgame lives in this repo, so it's backed up with every session commit.**

---

## Session 39 (2026-12-11): hackgame shop build, passed

**About 90 of 110 minutes.** Ended early at his request, in a good mood. A light session, no new concepts.

- **Spec locked first:** shop, potions, sword, orcs, a 6-key validator and a 13-row frozen table. **He argued two points and won the second:** a sword block of 3 now stops a hit of 2 (floor 0, not 1).
- **Step 1 hit the lesson for real:** his old 4-key save passed the *old* validator, then crashed with a `KeyError`. The feature shipped and the defence didn't.
- **First submission:** the sword ignored goblins because the hit logic was copied three times. He refactored to pick the monster, then run one block, which fixed it through the structure. Then he caught and fixed a dropped-print regression and an XP-tied-to-display-text trap (`xp_gained`).
- **Final:** no fight is silent. With a sword, goblins hit for 0–7 and orcs for 0–12, never negative.
- **Parked, his own idea:** an AI-generated Wireshark/pcap challenge generator with background traffic, open-source for students.

---

## Session 38 (2026-12-10): picoCTF crypto ladder, 3 flags

**120 of 120 minutes, on time.** CTF only, his choice. Every solve was a Python script he wrote.

- **basic-mod1:** solo apart from a question about lazy `map` objects. Fixed his own `int()` bug and **checked the digit offset with `ord`/`chr` probes before relying on it**. Refactored nine lines of `if/elif` into a single `CHARSET` lookup.
- **basic-mod2:** the modular inverse was taught directly. He wrote `mod_inverse` from the definition and could justify skipping the `% 41` step. He hit **the infinite loop when a number has no inverse (82 mod 41)**, bounded it, and made it raise `ValueError` with a message saying which number failed. Security lesson: a loop that input can keep running is a denial-of-service bug.
- **Transformation (RE):** taught `<<` and he generalised it to 2ⁿ himself. Asked the sharp question *"one equation, two unknowns?"* Reached hint tier 3 on `//` and `%`. **Got the flag but is still confused about why it works.** That's the opener next session.
- **Still open:** naming each stage separately was asked for three times and only half done. Tutor error: the pass condition said `picoCTF{...}`, but this instance's flag format was `academy{...}`.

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
| Python | L2 (in progress) | Last active 2026-12-11: **hackgame** shop build. Acts 1–2b + shop done. |
| Bash | L2 (in progress) | 1 of 2 script challenges done. **Increment 12 (`install.sh`)** is the gate, unspecified, and starts with drills. |
| Linux CLI (Bandit) | **level 17 solved** | at bandit18; 18 → 19 next |
| Concepts | Archived | Reinstatable |
| Scenarios | Locked | Unlocks on Python L2 + Bash L2 |

## Active Weak Points

| ID | Track | What | Retest |
|---|---|---|---|
| WP006 | bash | Script authoring, quoting / word splitting | No date. Tested by the next Bash build. |

## Builds

- **`hackgame`** (`projects/hackgame/`): Acts 1, 2a, 2b and the **shop build** done. 2c (signing) next, then client/server on his own server, then a memory scanner.
- **Parked idea (his):** pcap challenge generator. Raise it when he wants to go deep on Wireshark.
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

- Write-ups archived: **11** · Track challenges: **11.5** · CTF flags: **20** · **Bandit levels cleared: 18** (0 → 17)
- Sessions: **39** · Hours: **~44.25** · **Cross-track connections: 27**
- **Weekly summary (12-08):** 1.1 hours over 1 session in the past 7 days, first session after a 49-day gap.

## Lab Status

- Pop!_OS laptop · `sectools` at `~/sectools`, 136 tests, **no remote (backup declined 12-08)**
- `overthewire/` and `ctf-work/` are gitignored scratch. **`bandit17.key` lives there and must never be committed.**
- Bandit notes: [external/bandit-notes.md](external/bandit-notes.md) · CTF notes: [external/cylab-notes.md](external/cylab-notes.md)
