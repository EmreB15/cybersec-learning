# Cybersecurity Training Dashboard
*Last updated: 2026-12-13 — Session 41. Six days running. Came in very low on energy, did Bandit 21 → 23 anyway.*

---

## Pickup Here

> **Next session: Monday 12-14.** Daily target: 30+ minutes counts as a session, 2 hours is the ideal. Head-of-year review #4 is due **12-22**, and Fable goes first.
>
> **His pick of:**
> - **bandit.sh step 4, `save`.** It **replaces** the old line instead of appending, a spec change he won by argument (see [SPEC.md](bash-track/bandit-login/SPEC.md)). Uses `read -rsp`, then `grep -v` into a temp file, then `mv`, then `chmod 600`. Quote the ssh line first. **This finishes Bash L2.**
> - **cheat.sh, then hackgame Act 2c (`hmac`).** The rig reports **missed** on every tamper, then signing flips them to **caught**. Open with the bool cheat.
> - **Bandit 23 → 24.** You write a script for cron to run, so do this one with a clear head. The 7-day push triggers on 12-20.
>
> *Still deferred: the Transformation retention check.*

---

## Head of Year

**Review #3, 2026-12-08: 🔴 RED.** Next review: **2026-12-22**.

1. **Four sessions of 30+ minutes by 12-22, never more than 7 days apart.** ✅ s36 ✅ s37 ✅ s38 ✅ s39 ✅ s40 (**met, and exceeded**)
2. Pickup note ≤150 words, lapsed queue deleted. ✅ done 12-08
3. sectools private backup: declined. **hackgame and bandit.sh live in this repo, so they're backed up with every session commit.**

---

## Session 41 (2026-12-13): Bandit 21 → 23, low energy

**About 20 minutes of a planned 35.** He arrived very low on energy and offered to skip, but came anyway: *"once i miss one day it starts a knock on effect."*

- **21 → 22:** followed the trail from `/etc/cron.d` to the script to the `/tmp` copy. One nudge: read the path after `>`, and copy-paste the random filename instead of typing it.
- **22 → 23:** `md5sum` explained in one sentence. He worked out the filename as bandit23 would.
- Logged in with his own `bandit.sh`. Saved both passwords with `read -rs`, a preview of step 4.

---

## Session 40 (2026-12-12): Bandit 18 → 21, then bandit.sh

**About 120 minutes: 110 planned plus a 20-minute extension he asked for.** His pick was Bandit plus Bash, but not loginwatch.

- **Bandit 18 → 21.** Running a remote command over ssh to get past `.bashrc`. Setuid. Then the `nc` listener, where he named his own mistake: *"I thought it was connecting to something to read from it."* That led to reverse shells.
- **bandit.sh** (his second-ever Bash script): started with a typed drill, then steps 1–3 green. `./bandit.sh 21` now logs straight in, and the password goes through `SSHPASS`, never through ssh's arguments.
- **He questioned the design twice and changed it once.** First, why the store lives outside the repo: the repo is public, so code goes in and secrets stay out. Second, why `tail`. He then argued that `save` should **replace** rather than append, and the spec was changed by argument.
- **Parked:** `mklevel.sh`, a Bandit-level generator. He sees it as part of the same AI challenge-generator family as the pcap idea. **Queued:** `cheat.sh`, the Bash lane for hackgame.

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
| Bash | L2 (in progress) | Last active 2026-12-12. **bandit.sh** steps 1–3 green, and `save` (step 4) finishes script challenge 2 of 2. loginwatch is on hold at his request. |
| Linux CLI (Bandit) | **level 20 solved** | at bandit21; 21 → 22 next |
| Concepts | Archived | Reinstatable |
| Scenarios | Locked | Unlocks on Python L2 + Bash L2 |

## Active Weak Points

| ID | Track | What | Retest |
|---|---|---|---|
| WP006 | bash | Script authoring, quoting / word splitting | No date. s40 was mixed: quoting holds where he's been burned before and slips on new kinds of line. Tested again by bandit.sh step 4. |

## Builds

- **`hackgame`** (`projects/hackgame/`): Acts 1, 2a, 2b and the **shop build** done. 2c (signing) next, then client/server on his own server, then a memory scanner.
- **Parked ideas (his):** pcap challenge generator, plus an AI Bandit-level generator, which he sees as the same family. Raise them when he wants to go deep.
- **`bandit.sh`** (`bash-track/bandit-login/`): steps 1–3 done, `save` next. His own daily-use tool.
- **`cheat.sh`** (queued): Bash attack rig against hackgame saves, to run before Act 2c.
- **`loginwatch`**: increment 11 complete. **On hold at his request (12-12).**
- **`passcheck`**: finished, 88 tests. Nothing reopens unless he asks.
- **Coming, early 2027:** his cat-monitor sensor home lab.

---

## Checkpoints

- [x] Diagnostic · Bash L1 · Python L1 · Concepts L1 · two weak points mastered · 10+ archived write-ups
- [x] First L2 challenge · first multi-file program · first CLI · first test suite · first locked acceptance criterion
- [x] `passcheck` end to end · first Bash script · first no-hint Bash *(2026-10-20)*
- [x] **First service identified by version scan before sending a credential: Bandit 16, his own question** *(2026-12-08)*
- [x] **First game built from scratch and cheated by its own author** *(2026-12-09)*
- [x] Bandit 17 · **Bandit 20**
- [x] **First Bash tool built for his own daily use: bandit.sh** *(2026-12-12)*
- [ ] Lab VM installed · Scenarios unlocked · all active tracks at Level 3

## Portfolio Stats

- Write-ups archived: **11** · Track challenges: **11.5** · CTF flags: **20** · **Bandit levels cleared: 21** (0 → 20)
- Sessions: **40** · Hours: **~46.25** · **Cross-track connections: 29**
- **Weekly summary (12-08):** 1.1 hours over 1 session in the past 7 days, first session after a 49-day gap.

## Lab Status

- Pop!_OS laptop · `sectools` at `~/sectools`, 136 tests, **no remote (backup declined 12-08)**
- `overthewire/` and `ctf-work/` are gitignored scratch. **`bandit17.key` lives there and must never be committed.**
- Bandit notes: [external/bandit-notes.md](external/bandit-notes.md) · CTF notes: [external/cylab-notes.md](external/cylab-notes.md)
