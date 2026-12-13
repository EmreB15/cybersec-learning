# bandit.sh: spec

**Frozen 2026-12-12 (session 40).** This spec changes only by argument.

## What it does

```
./bandit.sh 21          # log in as bandit21, with no password prompt
./bandit.sh save 22     # ask for bandit22's password (hidden) and store it
```

## Fixed decisions

- **Password store:** `~/.bandit_passwords`. It lives outside the repo, so it can never be committed. Mode `600`.
  The format is one entry per line, `<level> <password>`, for example `21 abc...`.
- **Host:** `bandit.labs.overthewire.org`, **port** `2220`. Make both constants at the top of the script.
- **Login:** `sshpass -e`, with the password passed in the `SSHPASS` variable for that one command only.
  **A password never appears as a command argument.** Arguments are visible in `ps` to every user on the
  machine, and they are saved to your shell history.
- **Errors** go to stderr and exit with `1`. The script never calls ssh after an error.

## Acceptance table

| # | Run | Must happen |
|---|-----|-------------|
| 1 | `./bandit.sh` | usage line, exit 1 |
| 2 | `./bandit.sh abc` | "level must be a number", exit 1 |
| 3 | `./bandit.sh 99` (not saved) | "no saved password for bandit99", exit 1, no ssh |
| 4 | `./bandit.sh 21` (saved) | logged in as bandit21 with no password typed |
| 5 | `./bandit.sh save 22` | prompt `Password for bandit22: `, typing **not shown**, stored |
| 6 | after row 5 | `ls -l ~/.bandit_passwords` shows `-rw-------` |
| 7 | save 22 twice with different values | `./bandit.sh 22` uses the **newer** one, and the file holds **exactly one** `22` line |
| 8 | `grep -n 'ssh' bandit.sh` | no line passes a password as an argument |

## Changes

- **2026-12-12, won by argument (Emre):** `save` **replaces** a level's existing line instead of appending a
  duplicate. The method: keep every other line with `grep -v`, add the new line, write the result to a temp
  file, then `mv` it over the store. The lookup keeps `tail -n 1` anyway, because the file can still be
  edited by hand. Row 7 is tightened to match.

## Out of scope tonight

Running a remote command (`./bandit.sh 18 cat readme`), tab completion, and encrypting the store.
