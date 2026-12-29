# Offline verification

Python 3.9+ · standard library only. Run from the repository root.

```sh
python tools/verify.py
```

Checks line counts, conditional blocks and C2 lengths, then reconstructs the five enabled entries in memory and compares the exact bytes with GFHP6V.ini. No game files are needed.

```sh
python tools/verify.py --output rebuilt.ini
python tools/verify.py --dol-dir "/path/to/Exported/files"
```

The first command creates a new file and refuses to overwrite an existing one. The second optionally reads your local 26 level DOLs and game_mainmenu.dol. It checks guard matches and overlapping patch sites across all 32 toggle combinations. Keep game data outside this repository.

This verifier only understands the code patterns in this release. It does not simulate gameplay or validate arbitrary Gecko codes.
