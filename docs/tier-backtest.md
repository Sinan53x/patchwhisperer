# Check a Meta power weight offline

For a quick comparison with win rate, reuse a frozen table of historical
observations. This check needs no model calls, credentials or API requests.

```sh
uv run python -m patchwhisperer.analysis.backtest observations.json --band asc --weight 1 --draws 2000 --seed 20261210
```

Supply a JSON array with one row per active hero per patch. Use only data
measured **before** that patch. Each row needs these fields.

| Field | Meaning |
| --- | --- |
| `pid` | Patch identifier |
| `label` | Direct change from the notes, one of `nerf`, `buff`, `mixed`, `untouched` |
| `asc_wr` | Pre-patch win rate |
| `asc_presence` | Pre-patch presence |

Substitute another band prefix for `asc` in both field names and the command.
Keep all heroes in the input, including unchanged ones, so the within-patch
means and spreads match the full roster. Supply finite values for both signals.
Keep the input file outside the repository or under `.tmp/`.

The tool compares pooled nerf-vs-buff AUC for standardized win rate with
the Meta power blend. An AUC of 0.5 means the score orders a random nerf
above a random buff half the time, counting ties as half wins. The reported
delta is the blend minus the baseline. Both use the same resampled patches.

Each ordered pair of patches has a fixed count of wins, ties and comparisons.
The bootstrap reuses these counts, including cross-patch comparisons and
repeated patches. Draws missing either label are excluded and counted via
`valid_draws`. The 95% interval uses the empirical 2.5th and 97.5th percentiles.

Use a small draw count to check input wiring. Keep the seed, row order and
draw count fixed when comparing changes. Run the broader research evaluation
for per-patch precision, within-patch resampling, held-out performance and
model selection before changing production weights.
