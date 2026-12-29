# Neighbours from Hell — GameCube Gecko Codes

**Author:** **[ChatGPT-6.3 Astra](https://github.com/codex)**  
**Project Lead & Playtesting:** [Still-Existionalist](https://github.com/Still-Existionalist)

**GFHP6V · Europe (PAL) · Revision 0 · Dolphin**

Four independent cheats in [GFHP6V.ini](GFHP6V.ini). All four are enabled by default. To use just one, open its text file below and copy the entire block into a new Gecko entry.

| Code | What changes |
|---|---|
| [Invisible Woody](codes/InvisibleWoody.txt) | Keeps Woody hidden while he moves and sets traps. In Peeping, the neighbour must first unlock the front door. |
| [Balance disc](codes/TrickMiniGame.txt) | Fills the trick meter automatically. The opening animation may still play. |
| [Slot machine](codes/SlotAuto.txt) | Takes the normal success path without manual reel matching. |
| [Freeze trick expiry](codes/FreezeExpiry.txt) | Stops the expiry meter in Bollywood, Elevation, Gong, Melonbra, Submarine and Sunny. The level clock keeps running. |

## Install

1. Stop emulation and open the Dolphin user folder. Back up any existing `GameSettings/GFHP6V.ini`.
2. If the file is absent, save the **raw** [GFHP6V.ini](GFHP6V.ini) there. If it exists, merge the entries under `[Gecko]` and the corresponding names under `[Gecko_Enabled]` once. Keep your other settings.
3. Enable cheats in Dolphin. In the game's properties, open **Gecko Codes** and select the features you want. Disable earlier Woody patches, including standalone Peeping variants.
4. Start the game normally. When changing code sets, restart emulation instead of loading a save state made with different patches.

To undo a change, uncheck the entry and restart emulation. To remove the package, restore your backup or remove only these four entries and their enabled names.

## Why the first door matters

Hiding Woody immediately in Peeping kept the neighbour from coming home. The patch waits until the script queues `unlock` for `porch/doortohallway`. It then refreshes the same Hidden bit used in the other 25 levels. You can still see Woody on screen.

## Testing

- The tester earned full scores in all 25 regular levels with Hidden active. In Peeping, the neighbour arrived normally and Hidden activated at the first unlock.
- Slot Auto and Freeze Expiry each passed a single-level spot check. Combined testing covered roughly half the game, with no memory errors reported during those runs.
- Other revisions and original hardware are unverified. If an event seems stuck, try disabling Freeze Expiry and restarting the level. Please include the level, Dolphin version, enabled codes and reproduction steps in any report.

[Technical analysis and address table](docs/TechnicalAnalysis.en.md) · [Offline verification](tools/README.md) · [Changelog](CHANGELOG.md)

## License

[MIT](LICENSE). This repository contains no game files.

## Contributors

### ChatGPT-6.3 Astra
- PowerPC static analysis and reverse engineering
- Gecko code design and implementation
- Verification tools and technical documentation

### Still-Existionalist
- Project conception and direction
- PC version comparative analysis
- Hidden-state hypothesis
- First-door unlock trigger identification
- Gameplay testing and validation

---

> This project began as something I once thought would remain an unfulfilled wish.
>
> Years later, curiosity brought me back to it.
>
> **Hook the keyframe.**
