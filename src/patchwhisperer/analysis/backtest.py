"""Offline, paired patch bootstrap for the Meta power nerf-vs-buff AUC.

Run with python -m patchwhisperer.analysis.backtest observations.json.
Each row needs pid, label, <band>_wr and <band>_presence. Include the full
roster for standardization. Only direct nerfs and buffs enter the AUC.
"""

import argparse
import json
import math
import random
from collections import defaultdict
from pathlib import Path
from statistics import quantiles

from patchwhisperer.analysis.tiers import META_PRESENCE_WEIGHT, _standardize


def pair_table(groups: list[list[dict]], band: str, weight: float):
    """Twice the wins and pair count for every ordered pair of patches."""
    positives, negatives = [], []
    for rows in groups:
        wr = [float(r[f"{band}_wr"]) for r in rows]
        presence = [float(r[f"{band}_presence"]) for r in rows]
        if not all(map(math.isfinite, wr + presence)):
            raise ValueError("need finite win rates and presence for the full roster")
        scores = _standardize(wr)
        if weight:
            scores = _standardize([
                w + weight * p for w, p in zip(scores, _standardize(presence))
            ])
        positives.append([s for s, r in zip(scores, rows) if r["label"] == "nerf"])
        negatives.append([s for s, r in zip(scores, rows) if r["label"] == "buff"])

    # A tie contributes half a win. Cross-patch pairs matter for pooled AUC.
    return [
        [
            (sum(2 * (a > b) + (a == b) for a in pos for b in neg), len(pos) * len(neg))
            for neg in negatives
        ]
        for pos in positives
    ]


def auc(table, draw) -> float | None:
    """Repeated indices retain patch multiplicity on both sides of the pair."""
    wins = pairs = 0
    for i in draw:
        for j in draw:
            w, n = table[i][j]
            wins += w
            pairs += n
    return wins / (2 * pairs) if pairs else None


def compare(rows, band, weight, draws, seed):
    groups = defaultdict(list)
    for row in rows:
        groups[row["pid"]].append(row)
    patches = list(groups.values())
    baseline = pair_table(patches, band, 0)
    candidate = pair_table(patches, band, weight)
    indices = range(len(patches))
    before, after = auc(baseline, indices), auc(candidate, indices)
    if before is None:
        raise ValueError("need both nerf and buff labels")
    rng = random.Random(seed)
    deltas = []
    for _ in range(draws):
        draw = rng.choices(indices, k=len(indices))
        base = auc(baseline, draw)
        if base is not None:
            deltas.append(auc(candidate, draw) - base)
    if len(deltas) < 2:
        raise ValueError("too few draws containing both labels")
    cuts = quantiles(deltas, n=40, method="inclusive")
    return {
        "band": band, "weight": weight, "patches": len(patches),
        "seed": seed, "draws": draws, "valid_draws": len(deltas),
        "win_rate_auc": before, "meta_auc": after, "delta": after - before,
        "delta_ci95": [cuts[0], cuts[-1]],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--band", default="asc")
    parser.add_argument("--weight", type=float, default=META_PRESENCE_WEIGHT)
    parser.add_argument("--draws", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20261210)
    args = parser.parse_args()
    if not math.isfinite(args.weight) or args.draws < 2:
        parser.error("use a finite weight and at least two draws")
    try:
        rows = json.loads(args.observations.read_bytes())
        result = compare(rows, args.band, args.weight, args.draws, args.seed)
    except (KeyError, ValueError, TypeError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
