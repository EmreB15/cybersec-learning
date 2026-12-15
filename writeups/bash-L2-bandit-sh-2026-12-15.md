# bandit.sh
**Track:** Bash | **Level:** L2 | **Date Completed:** 2026-12-15 | **Hints Used:** Tier 3 | **Time Spent:** ~2h 45m over 4 sessions (s40–s43)

## What This Was
A Bash tool for daily use with OverTheWire Bandit. `./bandit.sh 21` logs straight in as bandit21 with
no password typed. `./bandit.sh save 22` asks for bandit22's password (hidden) and stores it,
replacing any older entry for that level. Passwords live in `~/.bandit_passwords` (mode `600`),
outside the public repo, and never appear as a command argument. Spec and acceptance table:
[SPEC.md](../bash-track/bandit-login/SPEC.md).

## What I Built
[You fill this in]

## Key Concepts Used
- Arguments: `$#`, `$1`, `$2`, and a `mode` variable so `save` is checked once
- Input validation with a regex test: `[[ $level =~ ^[0-9]+$ ]]`
- Errors to stderr (`>&2`) with `exit 1`; `exit 0` to end the save path
- `read -rsp` reads a password without echoing it
- `SSHPASS=... sshpass -e`: the password goes through an environment variable for one command, never `ps`-visible arguments
- Safe file rewrite: `mktemp` → `grep -v "^$level "` into the temp file → append with `>>` → `mv` over the original → `chmod 600`
- Redirection: `>` is done by the shell and empties the target **before** the command runs; `>>` appends
- Anchoring a pattern with `^`, so level `2` does not match line `22 ...`

## What I Got Wrong First
[You fill this in. This section is mandatory.]

## Weak Points Flagged
- No new weak point. WP006 (quoting): every variable in the new save block was quoted without prompting.
- Teaching observation: redirection semantics. `mv "$tmp" > "$PASS_FILE"` would have emptied the store before `mv` ran, and `grep` without `>` would have printed passwords to the screen. Both were caught before the script ran.

## What I Would Do Differently
[You fill this in]

## Final Solution
[Add your final bandit.sh here]
