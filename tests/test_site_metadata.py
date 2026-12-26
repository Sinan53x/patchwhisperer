import os
from unittest.mock import Mock

import httpx
import pytest
from test_site import KB, FakeAPI, ok_fetch

from patchwhisperer.site.art import _metadata
from patchwhisperer.site.build import build_site


def test_default_build_reuses_art_metadata_only(tmp_path, monkeypatch):
    api = Mock(wraps=FakeAPI())
    api.ranks = Mock(return_value=[{"name": "Oracle", "tier": 1}])
    monkeypatch.setattr("patchwhisperer.sources.deadlock_api.DeadlockAPI", lambda: api)
    args = {
        "kb": KB,
        "out": tmp_path / "out",
        "cache_dir": tmp_path / "cache",
        "fetch": ok_fetch,
    }
    build_site(**args)
    first = (args["out"] / "index.html").read_bytes()
    assert api.hero_abilities.called
    api.reset_mock()
    api.ranks.reset_mock()
    build_site(**args)
    assert (args["out"] / "index.html").read_bytes() == first
    api.heroes.assert_not_called()
    api.ranks.assert_not_called()
    api.items.assert_not_called()
    # The fake returns empty ability lists for most heroes. Only hits persist.
    assert 1 not in [call.args[0] for call in api.hero_abilities.call_args_list]

    build_site(**args, refresh_metadata=True)
    api.heroes.assert_called_once()
    api.ranks.assert_called_once()
    api.items.assert_called_once()

    injected = Mock(wraps=FakeAPI())
    build_site(**args, api=injected)
    injected.heroes.assert_called_once()


def test_metadata_misses_and_expiration(tmp_path):
    path = tmp_path / "heroes.json"
    rows = [{"name": "Ivy"}]
    load = Mock(side_effect=[httpx.ReadTimeout("offline"), [], rows, rows, rows])
    with pytest.raises(httpx.ReadTimeout):
        _metadata(path, load, refresh=False)
    assert not path.exists()
    assert _metadata(path, load, refresh=False) == []
    assert not path.exists()
    assert _metadata(path, load, refresh=False) == rows
    assert _metadata(path, load, refresh=False) == rows
    assert load.call_count == 3
    os.utime(path, (1, 1))
    assert _metadata(path, load, refresh=False) == rows
    path.write_text("{")
    assert _metadata(path, load, refresh=False) == rows
    assert load.call_count == 5
