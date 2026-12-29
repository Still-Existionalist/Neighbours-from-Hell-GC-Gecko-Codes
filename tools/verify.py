"""Verify this package's Gecko subset. No game data needed for the default check."""
import argparse
import hashlib
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUPS = [
    ("TrickMiniGame", "TrickMiniGame", 104),
    ("Slot_Machine_Auto-complete", "SlotAuto", 78),
    ("Freeze_Trick_Timer_Expiry", "FreezeExpiry", 18),
    ("Invisible_Woody-All26-PeepingUnlock", "InvisibleWoody", 201),
    ("Silent_Fall_BBQ", "SilentFallBBQ", 4),
]
EXPIRY = {"bollywood", "elevation", "gong", "melonbra", "submarine", "sunny"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parse(lines):
    """Yield each conditional block's original-word checks and patch sites."""
    words = [tuple(int(v, 16) for v in line.split()) for line in lines]
    i = 0
    while i < len(words):
        guards, sites = [], []
        while i < len(words) and words[i][0] >> 24 == 0x20:
            address, value = words[i]
            guards.append((address + 0x60000000, value))
            i += 1
        while i < len(words) and words[i][0] >> 24 in (4, 0xC2):
            address, value = words[i]
            sites.append(0x80000000 | (address & 0xFFFFFF))
            i += 1
            if address >> 24 == 0xC2:
                i += value
                require(value and i <= len(words) and words[i-1][1] == 0, "Bad C2 length")
        require(guards and sites and i < len(words) and
                words[i] == (0xE0000000, 0x80008000), f"Invalid block at line {i+1}")
        i += 1
        yield guards, sites


def build():
    lines, enabled, groups = ["[Gecko]"], ["[Gecko_Enabled]"], []
    for title, stem, size in GROUPS:
        code = (ROOT / "codes" / (stem + ".txt")).read_text("ascii").splitlines()
        require(len(code) == size and all(re.fullmatch(r"[0-9A-F]{8} [0-9A-F]{8}", s)
                                          for s in code), stem)
        if stem == "SilentFallBBQ":
            require(code == ["2016AA64 4BF8B695", "2016AD38 4BF8B3C1",
                             "0416AD38 60000000", "E0000000 80008000"],
                    "Expected the tested BBQ-only Silent Fall block")
        groups.append(list(parse(code)))
        lines.extend(["$" + title + " [ChatGPT-6.3 Astra]", *code])
        enabled.append("$" + title)
    return "\r\n".join(lines + [""] + enabled + [""]).encode("ascii"), groups


def check_images(folder, groups):
    paths = sorted(folder.glob("game_level_*.dol"))
    require(len(paths) == 26, "Expected 26 game_level_*.dol files")
    for path in paths + [folder / "game_mainmenu.dol"]:
        data = path.read_bytes()
        offsets, bases, sizes = (struct.unpack_from(">7I", data, n) for n in (0, 72, 144))

        def word(address):
            for off, base, size in zip(offsets, bases, sizes):
                if base <= address <= base + size - 4:
                    return struct.unpack_from(">I", data, off + address - base)[0]
            return None

        hits = [[site for guards, sites in group if all(word(a) == v for a, v in guards)
                 for site in sites] for group in groups]
        level = path.stem.removeprefix("game_level_")
        expected = [2, 1, int(level in EXPIRY), 3 if level == "peeping" else 1,
                    int(level == "BBQ")]
        if level == "game_mainmenu":
            expected = [0] * len(groups)
        require(list(map(len, hits)) == expected, f"Unexpected matches: {level}")
        for mask in range(1 << len(groups)):
            active = [a for i, group in enumerate(hits) if mask & (1 << i) for a in group]
            require(len(active) == len(set(active)), f"Overlap: {level} mask {mask}")
    print(f"27 images x {1 << len(groups)} switch combinations passed")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--dol-dir", type=Path, help="Optional local directory of extracted DOLs")
    cli.add_argument("--output", type=Path, help="Create a new INI without overwriting files")
    args = cli.parse_args()
    bundle, groups = build()
    if args.output:
        with args.output.open("xb") as dest:
            dest.write(bundle)
    else:
        require(bundle == (ROOT / "GFHP6V.ini").read_bytes(), "INI differs from codes")
    print(f"{len(groups)} groups, {sum(x[2] for x in GROUPS)} code lines. SHA-256:", hashlib.sha256(bundle).hexdigest())
    if args.dol_dir:
        check_images(args.dol_dir, groups)
