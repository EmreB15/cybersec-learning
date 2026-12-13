# OverTheWire Bandit — notes log

Self-directed Linux CLI gym. Play at https://overthewire.org/wargames/bandit/

**How to use this file:** whenever a level stumps you, jot a line here — date, the level, and what tripped you up (a command you didn't know, a concept that didn't click). Don't paste passwords. At session start the tutor reads this and pulls recurring gaps into a teaching touch or a challenge.

Format: `YYYY/MM/DD  banditN→N+1 — what stumped me / what I learned`

Rule: struggle first, read the level's hint page, try commands. Only look at a walkthrough as a last resort — copying the answer teaches nothing.

---

<!-- entries below -->

when you run a command if you get a lot of output and the majority is errors or permission denied. use 2>/dev/null to throw the errors into a black hole and get the answer from the minority of the output.

xargs is used before a command but it is used after a pipe. If you want a command to read the path names but not the literal path names. So read the strings as a file target (the input) of the command being piped into.

---

2026/10/09  bandit11→12 — **ROT13 with `tr`.** *(logged by the tutor at Emre's request)*

Picked `tr` himself after reading the man pages of six candidate commands — the selection was the hard part and it was solo.

**The misconception that cost the time: `tr` has no concept of "13".** It does not take a shift amount. It takes **two character sets and maps them positionally** — 1st char of SET1 → 1st char of SET2, 2nd → 2nd, and so on. So you express a rotation by writing out both alphabets and letting the position do the work.
- A wrap-around is **two touching ranges in one set**: `n-z` immediately followed by `a-m`. `n-m` is not a range — ranges run forward, low to high.
- **Uppercase is separate.** `a-z` and `A-Z` are different characters to `tr`, so both halves go in both sets — and **in the same order on each side**, or letters silently map to the wrong case with no error at all.
- `-d` is delete mode and takes only **one** set — hence `tr: extra operand`. Substitution takes no flag at all.
- Don't wrap sets in `[ ]`: `tr` doesn't want them, and bash expands `[a-z]` as a filename glob before `tr` ever sees it.

**Generalises to any ROT-N, not just 13.** Positional substitution + two touching ranges.

**Side lesson, self-corrected: `>` vs `|`.** `cat data.txt > tr -d 13` tried to create a *file literally called `tr`* (`>` expects a filename; home is read-only on Bandit → `Permission denied`). `|` sends output to a **command**. File versus process — spotted and fixed unaided.

---

2026/10/09  bandit12→13 — **the `file`-driven decompression loop. The hardest level so far, and the one that built the reflex.** *(logged by the tutor at Emre's request)*

**Step 1, and the real blocker: it's a HEXDUMP, not a compressed file.** `file data.txt` said **`ASCII text`** — and `bzip2`/`gzip` both refused it for exactly that reason. A hexdump is a *human-readable rendering* of bytes, not the bytes: `1f8b` on screen is **four ASCII characters** on disk, where the real file holds **two** bytes, `0x1f` and `0x8b`. You're holding a photograph of a file.
- **`hexdump` and `hd` only travel one way** (bytes → text). **`xxd -r` reverses it** — and `xxd`'s output format is exactly what the dump looked like. `xxd -r data.txt > data.bin`.

**Step 2 onward — the loop, ~9 layers deep:** `file <thing>` → read the format it names → run that tool → `file` the result → repeat. gzip → bzip2 → gzip → tar → … until a text file with the password falls out.

**MAGIC NUMBERS — the payoff, and it was visible in the raw dump the whole time.** The dump opened with `1f 8b 08`: **`1f 8b` is gzip's signature**, present at the start of every gzip file. Further in sat `BZh91AY&SY`, **bzip2's signature**. **This is literally how `file` works** — it reads the leading bytes and looks them up in a table of known signatures. The table was on screen in raw form.

**TWO TOOL MECHANICS THAT COST ATTEMPTS:**
- **`gzip` decides by FILENAME EXTENSION, not content** → `unknown suffix -- ignored` until the file was renamed to end `.gz` (`.gzip` was not accepted either). **This is why the level tells you to use `mv` — the rename is load-bearing, not housekeeping.**
- **`tar` ignores the extension entirely but requires `-f <file>`** to name the archive; without it tar reads stdin, i.e. the terminal → `Refusing to read archive contents from terminal`. `tar -xf <file>`.
- **So: `file` tells you the *real* format from the bytes; the extension only tells `gzip` whether it's willing to try. Two different things, and only one of them is honest.**

**Defender's note:** extension-based trust is a live attack surface — `invoice.pdf.exe`, or a web upload filter that accepts `.jpg` and never reads the bytes. **Content inspection (magic numbers) is the control; extensions are attacker-supplied input.** Same instinct as the `split` fragments in Piece by Piece the same session: identify the artefact from what it *is*, not from what it's labelled.

**Cold-redo (~2026-11-06):** given a hexdump, is `xxd -r` the first move, and is `file` run between **every** decompression step rather than guessing the next tool?

---

2026/10/18  bandit13→16 — **three levels in ~50 minutes. Fast, but the commands were looked up.** *(logged by the tutor; Emre's own account: "I used AI chatbots to help me with what commands i need. For the most part once i got the command it was easy to --help and get the arguments and flags correct.")*

**13→14 `ssh -i`** — a private key is an *identity file*, not a password; `-i sshkey.private` plus the usual non-standard `-p 2220`.
**14→15** — submit the current password to a port on localhost. The level is not a puzzle about files at all; it is the first one where the answer is **talking to a service**.
**15→16** — same shape, but the port speaks **SSL/TLS**, so a plain connection returns garbage or hangs. A TLS client is required.

**THE HONEST ENTRY, and the reason a redo is queued.** On these three levels *the command IS the answer* — there is no parsing, filtering or decoding underneath, so "which tool do I need" was not a tool-lookup in the sense the CTF rules permit (tool-lookups fine, answer-lookups not). The passwords are banked; the recall is unproven.

**What was genuinely self-served and should be kept:** once the tool was named, `--help` carried the flags every time. Reading a tool's own documentation to get its arguments right is the half of this that transfers.

**COLD REDO (~2026-11-01), graded on two things only and nothing else:**
1. Given "submit the password to a port on localhost" — does a plain TCP client arrive **unaided**?
2. When the level says the port speaks SSL — is a TLS client reached for **deliberately**, rather than retrying the plain client and wondering why the output is garbage?

Flag capture is not the criterion. Tool recall is.

2026/12/08  bandit15→16 (redo) and bandit16→17 — **first session back after 49 days.** *(logged by the tutor)*

**15→16 redo:** `cat /etc/bandit_pass/bandit15 | openssl s_client -connect localhost:30001 -quiet`. `openssl` is a toolbox; `s_client` is its TLS client, the encrypted version of `nc`. Don't read the `openssl` man page. Search it (`-help 2>&1 | grep connect`).
**Login fail that wasn't:** the saved bandit16 password failed, then worked unchanged. A password field is invisible, so a stray space or double paste looks identical. Paste slowly, once, before you decide it's wrong.

**16, self-served:** `nc -z localhost 31000-32000` lists only open ports (`-zv` lists all 1,001 on that server's `nc`, which is noise).
**His own question, and the right one:** *"is there not a safer way to check if TLS is on the port?"* Don't send a credential to a service you haven't identified. → `nmap -sV -p <ports> localhost`. nmap calls TLS **`ssl/`**. `ssl/echo` just repeats you back; `ssl/unknown` on 31790 was the target, and its fingerprint showed `Wrong!\x20Please\x20enter...` (`\x20` = space).
**Finding flags you don't know the name of:** search for what you want to find out (`grep -i service`), not the answer you hope for. Skim `--help`'s CAPITAL headings first.

**The key:** 31790 returns an RSA private key. Saved to `overthewire/bandit17.key`. SSH rejected it at `0664` (others can read it). Digits are owner/group/others; 4=read, 2=write, 1=execute. **`chmod 600`, not `chmod -600`**: a leading `-` *removes* those bits, which locked him out of his own key (`Permission denied` instead of `bad permissions`).

2026/12/12  bandit18→19, 19→20, 20→21 (session 40). *(logged by the tutor)*

**18→19: `.bashrc` logs you out.** `.bashrc` runs when bash starts an **interactive** shell, the kind with a prompt. You don't need a prompt, only one command's output. Anything after the hostname is run remotely instead of a login shell: `ssh user@host -p 2220 <command>`. Found from the usage line of bare `ssh`. **Quoting trap:** `ssh host ls | grep x` runs `grep` on *your* machine. Quote the whole remote command: `ssh host 'ls | grep x'`.
**19→20: setuid.** A program normally runs as whoever starts it. A setuid one (`s` in place of the owner's `x` in `ls -l`) runs as the file's **owner**. `bandit20-do` is owned by bandit20, so whatever it runs, it runs as bandit20. Real world: `passwd` is setuid root, and a buggy setuid-root program is a privilege-escalation path.
**20→21: you are the server.** *His words: "I thought it was connecting to something to read from it."* `suconnect` is a client. You start the listener (`nc -l <port>`) in tab 1 and run `suconnect <port>` in tab 2, with **both tabs on the Bandit server** (`localhost` means *that* machine). Type the bandit20 password into **tab 1**. The bandit21 password comes back in **tab 1**. Once a connection is open, data goes both ways. Attacker listens, victim connects out: that's a **reverse shell**.
**Stumpers:** a listener started on the laptop gave "could not connect". The first run worked, but he read tab 2's "sending next password" and missed the password in tab 1, so he redid it.
