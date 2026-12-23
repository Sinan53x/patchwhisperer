import asyncio

import pytest
from test_poller import _post

from patchwhisperer.bot import poller, state
from patchwhisperer.bot.reload import on_current_code


@pytest.fixture
def package(tmp_path):
    root = tmp_path / "pkg"
    root.mkdir()
    (root / "a.py").write_text("x = 1\n")
    return root


def test_job_runs_when_the_pull_brings_no_code(package, tmp_path):
    (package / "prompt.md").write_text("old")
    ran = []
    job = on_current_code(
        ran.append, tmp_path, root=package,
        sync_fn=lambda _: (package / "prompt.md").write_text("new"),
    )
    job("1")
    assert ran == ["1"]


def test_new_code_stops_the_poll_loop_and_leaves_the_post_pending(
    package, tmp_path, monkeypatch
):
    db = tmp_path / "s.db"
    state.init_db(db)
    state.seen_mark("1", "t", "d", "analyzed", db)
    monkeypatch.setattr(poller, "fetch_patch_posts", lambda count: [_post("2")])
    ran = []
    job = on_current_code(
        ran.append, tmp_path, root=package,
        sync_fn=lambda _: (package / "a.py").write_text("x = 2\n"),
    )
    with pytest.raises(SystemExit):
        asyncio.run(asyncio.wait_for(poller.poll_loop(job, db), 10))
    assert ran == []
    assert state.seen_get("2", db) is None
