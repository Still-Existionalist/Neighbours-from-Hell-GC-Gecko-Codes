# Technical notes · GFHP6V revision 0

[Project overview](../README.md) · [Offline verification](../tools/README.md)

## Finding each patch site

The main executable matches the menu DOL. Each level loads its own executable, so a menu address can point to unrelated instructions once gameplay starts. We matched instruction sequences in each level and converted offsets to virtual addresses using the DOL section headers.

A Gecko `20` condition checks an original instruction. A matching block uses `04` for a single word or `C2` for a PowerPC hook. `E0000000 80008000` closes the conditions. These addresses are specific to the European revision tested. Field names below describe observed behavior.

## Player state

At the update hook, r3 points to the player after a successful lookup. The last instruction replays the displaced load.

```asm
lwz   r30, 0x1C(r3)
ori   r30, r30, 4
stw   r30, 0x1C(r3)
lwz   r30, 0x10(r27)
```

This preserves other flags and leaves the entered-object name at +0x3C untouched. The in_hideout event path also looks up that object. NoiseMgr and FightCommand check the Hidden bit. In Buffet, the neighbour ignored Woody and the dog's alert meter stayed down. Other code can still clear the bit between updates.

### Peeping

The opening stalled with Hidden active from the start. A room-name trigger also failed in testing. The working version uses an alignment byte at 802944BF after the start string in emulated memory.

| Address | Action |
|---|---|
| 80003B48 | Reset the byte during NeighborScript construction. |
| 80004034 | Arm it after the porch-to-hallway unlock is queued. |
| 80112AB0 | Refresh Hidden only while armed. |

The trigger can precede the visible animation. The exact reason early hiding blocks the opening remains unresolved.

## Mini-games and expiry

- **TrickMiniGame** forces the central zone and returns 32767 as the progress increment. The caller caps progress at the target and runs the usual finish sequence.
- **SearchMiniGame** branches to the matched-reel path. State 1 at +0x14 still runs its finish countdown before state 2. HideMiniGame is unchanged.
- **ExpireScript** replaces the elapsed-time increment with a NOP. In Submarine, the icebox trick normally reaches the crab_getaway callback. The patch freezes the current count and cannot undo an expiry that already occurred. Other events using the same script can also be affected.

## Silent Fall (BBQ only)

In `game_level_BBQ.dol`, the failure sequence queues the fall at `8016AA64` and then queues a job for `MakeNoiseCallback` at `8016AD38`. Both calls target `800F60F8`. The two Gecko conditions check the original branch instructions. Only the second call is replaced with `60000000` (NOP). This leaves the fall, object cleanup and the dog's wake-up handler intact.

The standalone four-line patch passed gameplay testing. An experimental multi-level bundle failed in BBQ despite having the same opening block. The cause remains unknown. The verifier checks the standalone block against all level images and the menu.

## Level addresses

Hexadecimal runtime addresses. Peeping lists reset, arm and refresh in order. Disc lists the zone branch and increment getter. A dash means no expiry patch.

| Level | Hidden | Disc | Slots | Expiry |
|---|---|---|---|---|
| bath | 80111DC4 | 8015F38C, 8015F240 | 8015D074 | - |
| BBQ | 80115884 | 80162E4C, 80162D00 | 80160B34 | - |
| birthday | 80110F90 | 8015E558, 8015E40C | 8015C240 | - |
| bollywood | 80132F84 | 8017AAE8, 8017A99C | 801787D0 | 800EE6A4 |
| buffet | 80114CF0 | 801622B8, 8016216C | 8015FFA0 | - |
| DIY | 8011984C | 80166E14, 80166CC8 | 80164AFC | - |
| elevation | 8010E20C | 8015B7D4, 8015B688 | 801594BC | 800C992C |
| finale | 8011ADE0 | 801683A8, 8016825C | 80166090 | - |
| fitness | 80114CB4 | 8016227C, 80162130 | 8015FF64 | - |
| gong | 80114B9C | 80162164, 80162018 | 8015FE4C | 800D02BC |
| harpoon | 80114694 | 80161C5C, 80161B10 | 8015F944 | - |
| kite | 8010BE10 | 801593D8, 8015928C | 801570C0 | - |
| laundry | 8010FCF4 | 8015D2BC, 8015D170 | 8015AFA4 | - |
| lifeboat | 801183C0 | 80165988, 8016583C | 80163670 | - |
| melonbra | 8011D7BC | 8016AD84, 8016AC38 | 80168A6C | 800D8EDC |
| mothersday | 80118A80 | 80166048, 80165EFC | 80163D30 | - |
| peeping | 80003B48, 80004034, 80112AB0 | 80160078, 8015FF2C | 8015DD60 | - |
| piano | 80111AC0 | 8015F088, 8015EF3C | 8015CD70 | - |
| picnicboat | 801172B4 | 8016487C, 80164730 | 80162564 | - |
| pie | 801105D0 | 8015DB98, 8015DA4C | 8015B880 | - |
| piglet | 8010ED9C | 8015C364, 8015C218 | 8015A04C | - |
| podium | 80111A90 | 8015F058, 8015EF0C | 8015CD40 | - |
| redbull | 801172F0 | 801648B8, 8016476C | 801625A0 | - |
| submarine | 801172FC | 801648C4, 80164778 | 801625AC | 800D2A1C |
| sunny | 80115F20 | 801634E8, 8016339C | 801611D0 | 800D1640 |
| waterski | 80118150 | 80165718, 801655CC | 80163400 | - |
