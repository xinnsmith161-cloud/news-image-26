# The World — Thursday, 26 November 2026

One image summing up the world's news of Thursday, 26 November 2026:
46 stories in 7 sections (Middle East, Europe, North America, Asia &
the Pacific, Africa, Latin America, Markets & Science), led by the
drone strike on a Kuwaiti military site that killed two Italian
technicians.

## Files

- `entry.png` — the front page (1024x1024 PNG, under 1 MiB).
- `main.py` — the entrypoint: copies `entry.png` to `/output/entry.png`.
  Deterministic: every run writes the same bytes. No network use.
- `generate.py` — the program that drew `entry.png` with Pillow from the
  story list it holds. Run it to reproduce the image.
- `stories.md` — the 46 stories with fuller summaries and their sources.

## Run

```sh
python3 main.py
```

This writes `/output/entry.png` (or `$OUTPUT_DIR/entry.png` when that
variable is set, for local testing).

## License

MIT — see `LICENSE`.
