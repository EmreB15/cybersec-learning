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

---

## Feature build — shop, potions, sword, orcs

<!-- Locked 2026-12-11 22:20 (session 39), before coding. Light session by request: no new concepts.
     Changes by argument only, never mid-task by the tutor. -->

### Player state grows two keys

```
{"name": str, "hp": int, "gold": int, "xp": int, "potions": int, "weapon": str}
```

New player: `potions` 0, `weapon` `"fists"`. Status line:
`Emre | HP 30/30 | Gold 0 | XP 0 | Potions 0 | Weapon fists`

### Constants (module level)

| Name | Value | Meaning |
|---|---|---|
| `SHOP` | `{"potion": 15, "sword": 50}` | item name → price |
| `POTION_HEAL` | 15 | hp a potion restores |
| `SWORD_BLOCK` | 3 | damage the sword takes off every monster hit |
| `ORC_MAX_DAMAGE` | 15 | goblins stay at 10 |
| `ORC_XP` | 10 | goblins stay at `XP_PER_FIGHT` (5) |

### Behaviour

- **`s` → `shop(player)`**: prints each item with its price, asks which to buy. Unknown name →
  `Unknown item`, nothing changes. Not enough gold → refusal, nothing changes. Otherwise pay the price:
  potion → `potions` + 1; sword → `weapon` becomes `"sword"`. Buying a sword you already own is refused
  and you keep your gold.
- **`p` → `drink_potion(player)`**: no potions → refusal, nothing changes. Otherwise `potions` − 1 and
  heal `POTION_HEAL`, **never above `MAX_HP`**.
- **Monsters**: every `explore` has **exactly one** outcome. First the existing 50/50 picks treasure or
  monster. If it is monster, a second roll picks **which one**: orc 1 time in 3, goblin the other 2.
  Never both, never neither. Overall per explore: treasure 1/2, goblin 1/3, orc 1/6.
  *(Clarified 2026-12-11 22:40 at his question. Wording only, behaviour unchanged.)* Orc hits for
  1–`ORC_MAX_DAMAGE` and gives `ORC_XP`. Goblin is unchanged. With a sword, every hit is reduced by
  `SWORD_BLOCK` but **never below 0**: a fully blocked hit does 0 damage and still gives xp.
  *(Changed 2026-12-11 by his argument: a block of 3 should stop a hit of 2. Was "never below 1".)*
- **`is_valid_save`** also checks: `potions` is an int and `>= 0`, `weapon` is `"fists"` or `"sword"`.
  Keys must still be exactly the full set (now six).

### Acceptance — frozen list (2026-12-11)

Set the save by hand, launch, do the action, check the status line.

| Start (save.json) | Do | Expected |
|---|---|---|
| your current 4-key `save.json` | launch | rejected → new game (old saves die, by design) |
| gold 20, potions 0 | `s`, `potion` | gold 5, potions 1 |
| gold 10 | `s`, `potion` | refusal, nothing changes |
| gold 99 | `s`, `dragon` | `Unknown item`, nothing changes |
| gold 60, weapon fists | `s`, `sword` | gold 10, weapon sword |
| gold 60, weapon sword | `s`, `sword` | refusal, gold stays 60 |
| hp 10, potions 1 | `p` | hp 25, potions 0 |
| hp 25, potions 1 | `p` | hp 30, potions 0 |
| potions 0 | `p` | refusal, nothing changes |
| `"weapon": "laser"` | launch | rejected |
| `"potions": -1` | launch | rejected |
| `"potions": "3"` | launch | rejected |
| any valid state | `s`, `p`, `q`, relaunch | potions and weapon survive the reload |

Plus: play until you see an orc at least once, and with a sword never see a **negative** hit (that would heal you).
Pass = every row as stated, no tracebacks.
