# hackgame — SPEC

<!-- Locked 2026-12-09 (session 37), before Act 1 coding started.
     Changes by argument only, never mid-task by the tutor. -->

## The programme

Build a small terminal game, then hack it, then defend it, then hack the defence.

| Act | Build | Attack |
|---|---|---|
| 1 | The game: player, explore, rest, save file | (none yet: the save is plain JSON on purpose) |
| 2 | Sign the save so tampering is detected | Edit the save → beat the signature |
| 3 | Client/server split, hosted on his own server | Proxy that rewrites traffic → make the server authoritative |
| 4 | — | Mini memory scanner (`/proc/<pid>/mem`) against his own running game |

Targets are always his own game on his own machines. Nothing touches anyone else's game or server.

---

## Act 1 — the game

**File:** `game.py`, a single file, standard library only. Run with `python3 game.py`.
**Save file:** `save.json` next to `game.py`.

### Player state (one dict)

```
{"name": str, "hp": int, "gold": int, "xp": int}
```

`MAX_HP = 30` is a module-level constant, not stored in the dict.

### Functions

| Function | Does |
|---|---|
| `new_player(name: str) -> dict` | name given, hp = MAX_HP, gold 0, xp 0 |
| `show_status(player: dict) -> None` | prints one line: `Emre | HP 30/30 | Gold 0 | XP 0` |
| `explore(player: dict) -> None` | 50/50: **treasure** → gain 1–20 gold; **monster** → lose 1–10 hp, gain 5 xp. Prints what happened. |
| `rest(player: dict) -> None` | costs 10 gold, hp back to MAX_HP. With under 10 gold: prints a refusal, changes nothing. |
| `save_game(player: dict, path: str) -> None` | writes the dict to `path` as JSON |
| `load_game(path: str) -> dict` | reads the dict back from `path` |
| `main() -> None` | the game loop (below) |

### main()

1. Try to load `save.json`. If it does not exist (`FileNotFoundError`), ask for a name and make a new player.
2. Loop: show status, then ask for a command:
   - `e` → explore
   - `r` → rest
   - `q` → save and quit
   - anything else → `Unknown command`, loop again (no crash)
3. If hp drops to 0 or below after exploring: print `You died.` and exit **without saving**.

### Acceptance (pass = all four)

1. With no `save.json`, the game asks for a name and starts at `HP 30/30 | Gold 0 | XP 0`.
2. `e`, `r`, `q` and junk input all behave as above. Nothing crashes.
3. Play, press `q`, run again: the status line is **identical** to the one before quitting.
4. `save.json` opens in a text editor and is readable. (Deliberate. It is Act 2's target.)

---

## Act 2b — defence part 1: validate the save

<!-- Locked 2026-12-09 23:30 (session 37), after the cheat hunt, before coding. -->

**Why two defences.** Validation catches what is *impossible* (wrong type, missing key, hp 999 when
MAX_HP is 30). It cannot catch what is *possible but unearned* (gold 999: a real player could have
that). That needs signing, which is Act 2c.

### New function

`is_valid_save(data: object) -> bool`, True only if ALL of:

- `data` is a dict
- its keys are exactly `name`, `hp`, `gold`, `xp` (no missing, no extra)
- `name` is a str; `hp`, `gold`, `xp` are ints
- `0 < hp <= MAX_HP`, `gold >= 0`, `xp >= 0`

### main()

- No save file → ask for a name, as now. No message.
- Save file exists but is not valid JSON (`json.JSONDecodeError`), or `is_valid_save` says False →
  print `Save file is corrupt or has been tampered with. Starting a new game.` then ask for a name.
- The game never crashes because of what is in `save.json`.

### Acceptance — frozen input list (2026-12-09)

| save.json contains | Result |
|---|---|
| `{"name": "emre", "hp": 30, "gold": 0, "xp": 0}` | loads |
| `{"name": "emre", "hp": 5, "gold": 999, "xp": 0}` | **loads** (by design: Act 2c's problem) |
| *(empty file)* | rejected |
| `[]` | rejected |
| `{"name": "emre", "hp": 30, "xp": 0}` | rejected (missing key) |
| `{"name": "emre", "hp": 30, "gold": 0, "xp": 0, "admin": true}` | rejected (extra key) |
| `{"name": "emre", "hp": "banana", "gold": 0, "xp": 0}` | rejected |
| `{"name": "emre", "hp": 5.5, "gold": 0, "xp": 0}` | rejected |
| `{"name": "emre", "hp": 999, "gold": 0, "xp": 0}` | rejected |
| `{"name": "emre", "hp": 0, "gold": 50, "xp": 0}` | rejected |
| `{"name": "emre", "hp": 30, "gold": -5, "xp": 0}` | rejected |

Pass = every row behaves as stated, and none of them produces a traceback.
