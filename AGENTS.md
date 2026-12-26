# Working on PatchWhisperer

- Start with `git status --short` and the relevant diff. If resuming interrupted
  work, reuse existing edits, saved prompt artifacts and cached observations.
  Record what ran, what remains and the exact command to resume.
- For provider limits, keep the checkpoint and respect the reported reset.
  Avoid relaunching identical reviews or duplicating large inputs across agents.
  Share a compact diff, the specific question and the relevant fixture paths.
- Scope searches to `src/` and `tests/` first. For historical questions, select
  one patch and stage before reading full prompts. Summary timings, when
  recorded, live under `usage.stage_seconds` in `analysis.json`.
- Use focused offline tests while iterating. For example, run
  `uv run pytest -q tests/test_tiers.py` for tier math or
  `uv run pytest -q tests/test_pipeline.py -k stage3` for coverage and retries.
  Run `uv run pytest -q` and `uv run ruff check .` on the integrated change.
- Use `uv run pw demo` for offline replay. It checks pipeline plumbing with
  recorded responses. Prompt quality requires separate evaluation.
  Live `pw analyze` uses provider capacity and can write KB files even with
  `--no-kb-update`. Use a disposable KB copy for authorized experiments.
- For statistical experiments, freeze the inputs and seed. Start with a small
  sample to validate shapes and outputs. Cache quantities invariant across
  draws. Save the final settings and results together so follow-ups can
  inspect them without rerunning the experiment.
