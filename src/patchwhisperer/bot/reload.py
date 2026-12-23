"""Restart the watcher when a git pull changes the code it is running."""

import hashlib
import logging
from collections.abc import Callable
from pathlib import Path

import patchwhisperer
from patchwhisperer.kb.git import git_sync

log = logging.getLogger(__name__)

PACKAGE_ROOT = Path(patchwhisperer.__file__).parent


def source_digest(root: Path = PACKAGE_ROOT) -> str:
    h = hashlib.sha256()
    for p in sorted(root.rglob("*.py")):
        h.update(str(p.relative_to(root)).encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def on_current_code(
    job: Callable, repo_root: Path, *, root: Path = PACKAGE_ROOT, sync_fn=git_sync
) -> Callable:
    """Wrap `job` to pull first and exit if the pull brought new code.

    Prompts are read from disk on every call but Python modules only once, so a
    long-running process would pair new prompts with old code. launchd
    (KeepAlive) starts a fresh process, which finds the same work still pending.
    """
    started_with = source_digest(root)

    def run(*args):
        sync_fn(repo_root)
        if source_digest(root) != started_with:
            log.info("code changed on disk; exiting so launchd restarts the watcher")
            raise SystemExit(0)
        return job(*args)

    return run
