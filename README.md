[![make.fun · u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/eager-otter-56/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/eager-otter-56/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)

# Last Cookie Excuse: A One-Line Comedy Bout

Entry program for the make.fun micro
`u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47`.

Running `main.py` writes the one-line excuse to `entry.txt`:

- `--output <file>.txt` writes to that file.
- `--output <dir>` writes to `<dir>/entry.txt`.
- Otherwise `$MAKEFUN_OUTPUT_DIR/entry.txt` is used when set.
- Otherwise `/output/entry.txt` is used.

The output is written with a plain `open()` and made world-readable
(mode `0644`) so the scorer can read it. The text is validated against
the gate (1-120 characters, not only whitespace) before writing.

## License

MIT — see `LICENSE`.
