# Tome of Return clips in English and Japanese (`en/`, `ja/`)

- **Recorded:** 2026-12-14 on the Mac mini.
- **Build:** the same copy as the Korean clips (0.10.1, `/Volumes/ex512/indang-capture-work/tome-of-return`). The repo was not modified.
- **Method:** the built-in capture tour (`-- capture lang=en|ja`), recorded with Godot Movie Maker at 432×768 / 60fps, one run per language with a separate HOME.
- **Clips here:** 540×960 lanczos, 30fps, libx264 crf24, AAC 96k, faststart. Game sound included.
- **Masters:** 1080×1920 at crf12, on the Mac mini under `~/Movies/indang-shorts-capture/tome-of-return/{en,ja}/`.
- **File names** match the Korean clips (top level of this folder). The scene in each file is the same, but lengths differ by language: combat is real-time, so its length varies.
- **How clips were cut:** each screenshot the tour takes (119 shots) was matched to its frame in the movie, and clips run from shot to shot. The script is in the scratchpad (`tor/match.py`, `tor/cut.py`).
- **Promo don'ts:** see `game-facts.md` (no gems, PvP, "offline", etc.).

| File | en | ja | Contents (between shots) |
|---|---|---|---|
| 00-highlight | 28.3s | 28.3s | Montage: first encounter, mage AOE, hunting, combat, forge, enchant, world map, voyage, tutorial enchant → shatter |
| 01-title-class | 7.2s | 7.3s | Indangsoft logo → title → character select → class → stats → first town |
| 02-tutorial | 16.4s | 16.4s | Fisherman tutorial, crab, +6 Runed Longsword drop, potion quick slot, read scroll → **shatter**, mage tutorial |
| 03-first-battle | 4.0s | 4.0s | Beginner map → First Battle → loot → back to town |
| 04-shop-forge | 4.4s | 4.4s | Shop (sell, buy, gear, special) → stats → settings → forge → enchant odds |
| 05-mage-aoe-levelup | 4.7s | 4.7s | Forgotten Sluice → mage pack AOE → combat power up |
| 06-golden-monster | 5.8s | 5.4s | Dusk Forest hunt, rush result → swarm hunt |
| 07-combo | 5.3s | **30.0s** | Ashen Mine → Ember Canyon combat. The fight in en ended early, so the clip is short |
| 08-worldmap-sail | 10.6s | 10.6s | World map (all, recommended) → voyage |
| 09-town-fishing | 12.9s | 12.7s | Towns → fishing, cooking → hunting grounds → gold, blessing, power up → stats, shop, storage |
| 10-north-sail | 8.1s | 8.1s | Final voyage north (ship's log) |

## Language checks
- **Translation:** the game's own check reports 0 missing en/ja strings (2147 source strings). In the frames I checked (1.5s into each clip) all UI text was translated.
- **Untouched:** I did not look at every frame for Korean leftovers or text overflow. Check the frame before using a still.
- **Not made:** `shots/` stills (only the Korean ones exist). The 432×768 PNGs from the tour are in the copy at `build/screens-{en,ja}/`.
