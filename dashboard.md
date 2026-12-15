# Cybersecurity Training Dashboard
*Last updated: 2026-12-15 — Session 43. Eight days running. bandit.sh finished; the brief shape changes next session.*

---

## Pickup Here

> **Next session: Wednesday 12-16.** Daily target: 30+ minutes counts. Head-of-year review #4 is due **12-22**, and Fable goes first.
>
> **His ask (12-15):** back to **Python and easier work** while his mood recovers. *"I'm just really forcing myself to show up here every day even for 30 minutes."*
>
> - **Next:** a light **hackgame feature build with no new concepts**, like the s39 shop. Offer 2–3 features and let him pick.
> - **Brief shape:** goal + test, he tries first, opening with *"you've already been shown: …"*. Short replies.
> - **Parked until his mood is back:** cheat.sh (closes Bash L2), Bandit 23 → 24, and Act 2c (`hmac` is a new concept).
>
> *The bandit.sh write-up template is waiting for him: [writeups/bash-L2-bandit-sh-2026-12-15.md](writeups/bash-L2-bandit-sh-2026-12-15.md).*

---

## Head of Year

**Review #3, 2026-12-08: 🔴 RED.** Next review: **2026-12-22**.

1. **Four sessions of 30+ minutes by 12-22, never more than 7 days apart.** ✅ s36 ✅ s37 ✅ s38 ✅ s39 ✅ s40 (**met, and exceeded**)
2. Pickup note ≤150 words, lapsed queue deleted. ✅ done 12-08
3. sectools private backup: declined. **hackgame and bandit.sh live in this repo, so they're backed up with every session commit.**

---

## Session 43 (2026-12-15): bandit.sh finished

**About 25 of 40 minutes.** Ended early because the build was done. Eighth day in a row.

- **`save` works, and all 8 spec rows pass.** Checked: saving level 99 twice leaves one line holding the newer value, the store is still `600`, the other levels are untouched, and no temp files are left. The fake 99 entry was removed afterwards.
- **His strongest piece:** the mode switch compares against `save` once, and the existing number check covers both modes. That solves the objection he raised in s42.
- **What cost him:** redirection. `mv "$tmp" > "$PASS_FILE"` would have emptied the store before `mv` ran, and `grep` with no `>` would have printed passwords to the screen. Both were caught before the script ran.
- **His verdict on the phase:** *"terrible for the past 2 sessions. I dont feel like im learning here."* It had become transcription: a numbered list plus line-by-line fixes. **The brief shape changes from next session** (see Pickup).

---

## Session 42 (2026-12-14): password-store bug found, bandit.sh reset

**About 20 of 30 minutes.** Low energy for the second night in a row. Ended early at his request.

- **His bug report:** his first `>>` append to the password store landed on an existing line. The cause was a missing final newline: the file had been edited by hand, and `>>` never starts a new line on its own. The level on the joined line couldn't be found with `grep "^NN "`. **He fixed the file, and it was verified clean** without printing any secrets.
- **bandit.sh step 4:** he quoted the ssh line and wrote the `if`/`else` himself. He asked whether `-eq` works on strings (it doesn't: it silently treats words as 0). He objected to checking `save` twice and proposed a flag design instead, which is logged.
- **Tutor error:** I promised plain steps, then buried them in explanation. He called it out, and **the script was reset at his request.** Next time, give the full list up front.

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

## Track Progress

| Track | Level | Status |
|---|---|---|
| Python | L2 (in progress) | Last active 2026-12-11: **hackgame** shop build. Acts 1–2b + shop done. |
| Bash | L2 (in progress, **1.5 of 2**) | Last active 2026-12-15. **bandit.sh finished** at full weight. run-daily counts half weight, so one more script closes L2. cheat.sh is the candidate. |
| Linux CLI (Bandit) | **level 22 solved** | at bandit23; 23 → 24 next |
| Concepts | Archived | Reinstatable |
| Scenarios | Locked | Unlocks on Python L2 + Bash L2 |

## Active Weak Points

| ID | Track | What | Retest |
|---|---|---|---|
| WP006 | bash | Script authoring, quoting / word splitting | No date. **s43 positive:** every variable in the new save block was quoted without prompting. |

## Builds

- **`hackgame`** (`projects/hackgame/`): Acts 1, 2a, 2b and the **shop build** done. 2c (signing) next, then client/server on his own server, then a memory scanner.
- **Parked ideas (his):** pcap challenge generator, plus an AI Bandit-level generator, which he sees as the same family. Raise them when he wants to go deep.
- **`bandit.sh`** (`bash-track/bandit-login/`): **finished 12-15.** Logs in and saves passwords. His own daily-use tool.
- **`cheat.sh`** (next pick): Bash attack rig against hackgame saves, to run before Act 2c. **Would close Bash L2.**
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
- [x] **First Bash tool built for his own daily use: bandit.sh** *(started 12-12, finished 12-15)*
- [ ] Lab VM installed · Scenarios unlocked · all active tracks at Level 3

## Portfolio Stats

- Write-ups archived: **11** (1 more generated, waiting for him to fill in) · Track challenges: **12.5** · CTF flags: **20** · **Bandit levels cleared: 23** (0 → 22)
- Sessions: **43** · Hours: **~47.35** · **Cross-track connections: 29**
- **Weekly summary (12-15):** 9.1 hours over 7 sessions (12-08 to 12-14), inside the 5–10 hour target.

## Lab Status

- Pop!_OS laptop · `sectools` at `~/sectools`, 136 tests, **no remote (backup declined 12-08)**
- `overthewire/` and `ctf-work/` are gitignored scratch. **`bandit17.key` lives there and must never be committed.**
- Bandit notes: [external/bandit-notes.md](external/bandit-notes.md) · CTF notes: [external/cylab-notes.md](external/cylab-notes.md)
