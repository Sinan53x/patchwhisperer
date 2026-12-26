import pytest

from patchwhisperer.analysis.backtest import auc, compare, pair_table


def row(pid, label, wr, presence=0.5):
    return {"pid": pid, "label": label, "asc_wr": wr, "asc_presence": presence}


def test_pooled_auc_counts_cross_patch_pairs_repeats_and_ties():
    groups = [
        [row("a", "nerf", 0.6), row("a", "buff", 0.4)],
        [row("b", "nerf", 0.4), row("b", "buff", 0.6)],
        [row("c", "untouched", 0.5)],
    ]
    table = pair_table(groups, "asc", 0)
    assert auc(table, [2]) is None
    assert auc(table, [0, 1]) == 0.5
    assert auc(table, [0, 0, 1, 2]) == pytest.approx(6 / 9)


def test_bootstrap_pairs_draws_and_reports_degenerate_samples():
    rows = [row("a", "nerf", 0.5), row("b", "buff", 0.5)]
    result = compare(rows, "asc", 0, 100, 42)
    assert 0 < result["valid_draws"] < 100
    assert result["delta_ci95"] == [0, 0]
    assert result == compare(rows, "asc", 0, 100, 42)
    with pytest.raises(ValueError, match="both nerf and buff"):
        compare(rows[:1], "asc", 1, 100, 42)


def test_presence_can_reverse_the_order():
    rows = [row("a", "nerf", 0.4, 0.8), row("a", "buff", 0.6, 0.2)]
    result = compare(rows, "asc", 2, 20, 42)
    assert result["win_rate_auc"] == 0
    assert result["meta_auc"] == 1
