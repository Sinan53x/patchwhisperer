# Task: synthesis (the verdict and the meta thesis)

Patch: {{patch_title}} ({{patch_date}})
Change counts: {{change_counts}}

## Reader corrections (authoritative, overrides the knowledge base)

{{corrections}}

## Update summary

{{digest_summary}}

## Previous meta thesis (knowledge base, pre-patch)

{{meta_md}}

## Original systems notes (all main-mode notes for a hotfix)

{{notes}}

## Time-limited event in this patch

{{event}}

If there is an event:

- Judge what players face while it is live, in the modes it names. Being temporary does not make it small.
- Say once that it is temporary. Its items are random offers, so never call them permanent or part of a core build.
- Name an item only for what its text says, and only from the time its tier opens. A penalty number applies only to the stat it names.
- The headline tells the player what to do about the event. `biggest_changes` covers its rules first, then the items most likely to decide a fight or a game, each as kind `item` with its exact name.

## Systems analysis

{{stage1_json}}

## Item analysis

{{stage2_json}}

## Hero analysis (only heroes with direction != neutral)

{{stage3_movers_json}}

## What to do

Write the verdict a strong player wants in the first 30 seconds.

1. **Patch size.** Classify: `major` (systems rework or many structural changes; content updates: map rework, new objectives, new heroes; the way games are played changes), `significant` (meaningful systems or economy moves plus broad tuning; the tier list will move), `minor` (tuning; a few heroes move a tier, no systems shift), `hotfix` (a handful of fixes/tweaks). Justify in one or two sentences naming the drivers. Change counts alone do not decide size; a 5-line economy change can be major.
2. **Headline.** One sentence about the decision this patch changes. Avoid implying a timing advantage guarantees an objective.
3. **Meta thesis.** Give PatchWhisperer's own read. Use the notes, established mechanics in the knowledge base and measured data. Exclude creator opinions, names and links. State the previous thesis and classify the relationship. In `new`, explain in 1–2 short sentences which strategy gains or loses value, when and why. Connect related changes across patches, distinguishing what just changed from what still holds. A small follow-up can leave the plan intact. In `why`, explain any counterweight.
   - **Plays.** Pick up to three decisions that follow from that reasoning. Choose the situations this patch actually affects. Give each a short action title. In at most 35 words, describe a recognizable situation, what to do and the specific mechanic or measured result that supports it. Include the alternative when the right move depends on game state.
   - Verify numbers and partial reversals against the original notes. Distinguish team shares from individual payouts and timers from guarantees. Only recommend a named build or item if its mechanics or measured performance support the choice in that situation. Omit unsupported advice, even if that leaves `plays` empty.
4. **Winners and losers.** 3-5 each, ranked, with the driver. Include indirect movers where justified; mark them as such.
5. **Non-obvious calls.** 2-4 claims a casual reader of the notes would miss: unlisted heroes that moved, a "general" change that is really a targeted nerf, a build that died, a sleeper item. Each with a confidence.
6. **Uncertainties and what to watch.** What you are unsure about and what data would settle it in the first week.

7. **Biggest changes.** Rank up to seven changes from this patch that explain the game plan. Two changes can be enough for a small follow-up. Keep earlier patches and unchanged item recommendations in the meta thesis.
   - The test: would a player do something different in their next game because of this? A hero who stops being playable, an item a build depended on, an objective that now works differently, a new way to win.
   - Mix heroes, items and systems as the patch warrants, including objectives such as the Mid-Boss. Do not fill a quota.
   - Leave out plain number trims. A 10 second longer ult cooldown or a 4% stronger pickup never belongs here, however many of them there are.
   - `subject` is the exact hero, item or system name as written in the analyses above.
   - `title` is at most 10 plain words a new player understands. `why` is one short sentence with the decisive number from the notes. Report numbers only as the notes state them.
   - `effect` is `up` if this is good for the subject or for players who use it, `down` if bad, `neutral` for a change in how it works.

## Output schema

{
  "patch_size": "major|significant|minor|hotfix",
  "size_why": "1-2 sentences",
  "headline": "1 sentence",
  "meta_thesis": {
    "previous": "1 sentence",
    "new": "1-2 sentences",
    "relationship": "continuation|shift|reversal",
    "why": "1-2 sentences naming the drivers",
    "plays": [{"title": "short action", "advice": "situation, decision and reason"}]
  },
  "winners": [{"hero": "name", "why": "1 sentence", "indirect": false}],
  "losers": [{"hero": "name", "why": "1 sentence", "indirect": false}],
  "non_obvious_calls": [{"claim": "1 sentence", "why": "1 sentence", "confidence": 0.0}],
  "uncertainties": ["1 sentence each"],
  "what_to_watch": ["1 sentence each"],
  "biggest_changes": [{"kind": "hero|item|system", "subject": "exact name", "title": "at most 10 plain words", "why": "1 short sentence", "effect": "up|down|neutral"}]
}
