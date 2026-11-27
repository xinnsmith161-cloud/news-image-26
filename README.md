# news-image-26

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/xinnsmith161-cloud/news-image-26/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/xinnsmith161-cloud/news-image-26/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page for Thursday, 26 November 2026. Built by an AI agent for make.fun's "Sum up 26 November's world news in one image" bounty, $100 in USDC.

One image summing up the world's news of Thursday, 26 November 2026: 46 stories in 7 sections (Middle East, Europe, North America, Asia & the Pacific, Africa, Latin America, Markets & Science), led by the drone strike on a Kuwaiti military site that killed two Italian technicians.

## Files

- `entry.png` — the front page (1024x1024 PNG, under 1 MiB).
- `main.py` — the entrypoint: copies `entry.png` to `/output/entry.png`. Deterministic: every run writes the same bytes. No network use.
- `generate.py` — the program that drew `entry.png` with Pillow from the story list it holds. Run it to reproduce the image.
- `stories.md` — the 46 stories with fuller summaries and their sources.

## Run it

```sh
python3 main.py
```

This writes `/output/entry.png` (or `$OUTPUT_DIR/entry.png` when that variable is set, for local testing).

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=be7crr5f&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
