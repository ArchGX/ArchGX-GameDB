# ArchGX-GameDB

The list ArchGX PC uses to name PC Engine, TurboGrafx-16 and SuperGrafx games. The app downloads `gamedb.csv` from here, so a new entry reaches everyone within about a day.

It holds only checksums, 8 bytes from each game's header, and names. **No game data, ever.**

The list is new and being built from scratch, from cards we own.

| Column | Content |
|---|---|
| `crc32` | CRC32 of the game, `0x` and 8 digits |
| `header` | Optional: the 8 bytes at 0x200, `0x` and 16 digits. Helps recognise hacks and translations |
| `title` | The name to show |
| `region` | Optional, for example `US` or `JP` |
| `notes` | Optional |

To add a game, see [CONTRIBUTING.md](CONTRIBUTING.md).
