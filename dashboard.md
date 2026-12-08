# Cybersecurity Training Dashboard
*Last updated: 2026-12-08 — Session 36. First session back after 49 days. Rewritten short on purpose: head-of-year review #3 ruled that coming back should not mean walking into a pile of debt.*

---

## Pickup Here

> **Next session: [day he names]**
>
> **Open with a 2-minute win:** `chmod 600 overthewire/bandit17.key` (no dash) → `ls -l` shows `-rw-------` → `ssh -i` in as **bandit17**. Level 16 is otherwise solved.
>
> **Then pick one:**
> - **Bandit 17 → 18:** compare two files and find the one line that changed
> - **A fresh picoCTF challenge**, not a redo
> - **Python: cat-monitor alerter**, fake sensor readings in and alerts out (a warm-up for the home lab)

**Nothing is overdue.** The lapsed retest and redo queue was written off on 2026-12-08, not carried forward.

---

## Head of Year

**Review #3, 2026-12-08: 🔴 RED.** Four strong days (10-17 → 10-20), then 49 days of nothing, the second burst-then-vanish cycle. Next review: **2026-12-22**.

1. **Four sessions of 30+ minutes by 12-22, never more than 7 days apart.** Every session ends with "which day is the next one?" ✅ s36
2. Pickup note ≤150 words, lapsed queue deleted. ✅ done 12-08
3. sectools private backup: **he declined (12-08)**. sectools needs to become more real-world before he cares about it; revisit when the cat-monitor home lab starts.

---

## Session 36 (2026-12-08): Bandit 15 → 16 redo, 16 → 17 to the key

**68 of a stated 80 minutes**, ended by his choice, frustrated: *"struggled but i cant expect much if i dont do it consistently."*

**What he did himself:** found `nc -z` for the port scan · **refused to send his password to unidentified ports and asked for a safer way** · read nmap's fingerprint to pick 31790 without sending a credential · worked out `600` from the permission-digit rule.

**What cost him:** an invisible paste slip on the login · `chmod -600` (the dash removes permissions) · **two tutor errors**: suggesting `nc -zv` (it floods 1,001 lines on that server) and handing him nmap's word "version" to grep for.

---

## Track Progress

| Track | Level | Status |
|---|---|---|
| Python | L2 (in progress) | Last active 2026-10-19 |
| Bash | L2 (in progress) | 1 of 2 script challenges done. **Increment 12 (`install.sh`)** is the gate, unspecified, and starts with drills. |
| Linux CLI (Bandit) | **level 16 solved** | bandit17 login pending a `chmod` |
| Concepts | Archived | Reinstatable |
| Scenarios | Locked | Unlocks on Python L2 + Bash L2 |

## Active Weak Points

| ID | Track | What | Retest |
|---|---|---|---|
| WP006 | bash | Script authoring, quoting / word splitting | No date. Tested by the next Bash build. |

## Builds

- **`loginwatch`**: increment 11 complete, 136 tests across the suite. Increment 12 next, when he picks Bash.
- **`passcheck`**: finished, 88 tests. Nothing reopens unless he asks.
- **Coming, early 2027:** his cat-monitor sensor home lab.

---

## Checkpoints

- [x] Diagnostic · Bash L1 · Python L1 · Concepts L1 · two weak points mastered · 10+ archived write-ups
- [x] First L2 challenge · first multi-file program · first CLI · first test suite · first locked acceptance criterion
- [x] `passcheck` end to end · first Bash script · first no-hint Bash *(2026-10-20)*
- [x] **First service identified by version scan before sending a credential: Bandit 16, his own question** *(2026-12-08)*
- [ ] Bandit 17 · Lab VM installed · Scenarios unlocked · all active tracks at Level 3

## Portfolio Stats

- Write-ups archived: **11** · Track challenges: **11.5** · CTF flags: **17** · **Bandit levels cleared: 17** (0 → 16)
- Sessions: **36** · Hours: **~39.0** · **Cross-track connections: 26**
- **Weekly summary (12-08):** 1.1 hours over 1 session in the past 7 days, first session after a 49-day gap.

## Lab Status

- Pop!_OS laptop · `sectools` at `~/sectools`, 136 tests, **no remote (backup declined 12-08)**
- `overthewire/` and `ctf-work/` are gitignored scratch. **`bandit17.key` lives there and must never be committed.**
- Bandit notes: [external/bandit-notes.md](external/bandit-notes.md) · CTF notes: [external/cylab-notes.md](external/cylab-notes.md)
