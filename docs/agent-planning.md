# Agent planning

VERDANT-TOOLS owns the skill, workflow, and review tools. PROJECT-COLORADO owns game code, maps, and releases.

## Current

Use the [four-step builder checklist](../.agents/skills/game-asset-modeling/references/map-iteration.md#builder-checklist): treatment, landscape blockout and playable proof, full route, candidate verification. Its ledger tests are not evidence of a fully built or driven map.

## Proposed handoff from a working map

Author the expedition in the game first. The team owns the watershed, road alignment, pacing, scenery, and consequential trials. Once the baseline is playable, select which features are safe and meaningful to edit. Trailworks is a companion to this loop, not the authoring pipeline.

- **Player remix:** Saved edits belong to a separate variant. Begin with movable or scalable standalone obstacles or props; leave watershed, carved road features and baked collision in the foundation unless a purpose-built edit can update them together.
- **Developer refinement:** A request against a working map should identify the map revision, feature and desired change. Use that evidence to make a targeted patch and compare it in-engine. Promoting a variant or a requested change to the canonical map is a separate, reviewed repository change, never an automatic player edit.
- **First interoperability pilot (not implemented):** Pick one meaningful, already-playable obstacle that safely supports scaling. Prototype a stable feature ID, pinned foundation revision and bounded transform. Verify that rendered mesh and wheel contact agree, that save and reopen preserve the change, and that reverting restores the stock obstacle without altering the base route. Try the same handoff for one targeted developer refinement before expanding it. Don't start with a whole-map editor rewrite or a generator integration.

### Proposed playtest submission

1. Build from the treatment and trial ledger, then publish a playable baseline with a stable ID for each exposed obstacle. In Trailworks, a playtester can select one obstacle, reposition or scale it, and preview or undo the edit on their own copy. The revised surface should be driveable in that preview, not just look different.
2. **Submit proposed changes** sends only the edited features: map and baseline revision, obstacle IDs, original and proposed position/scale, and an optional note about what felt wrong. Show a brief before/after summary before submission. Prefer extending the existing private Trailworks review path over creating a second inbox, subject to checking that it supports this smaller change format.
3. The builder reviews the proposal against the trial ledger and can accept, revise, or reject it. If the live baseline has moved, flag the proposal for comparison instead of applying stale edits. Submission never updates the official map; accepted edits go through the normal review and release path.

## Proposed next pilot: in-engine visual QA

Start on playable Long Ascent II, not the unbuilt Hanging Meadows. Capture one parked station using the actual driver and chase cameras, and label the survey camera separately. Save source revision and dirty state, built-file hash, map and station, rig, camera parameters, viewport, and image hash. A telephoto survey image cannot count as player-camera proof; reject mixed-revision bundles. Keep output private and separate from field guides.

If a Hanging Meadows blockout is authorized later, use The Keel, its approach and exit, and the waterfall reveal. Block out the watershed first; verify the reveal from normal parked cameras before foliage and water dressing. Do not change global cameras or solve driving lines to prove the view.

Consider terrain engineering, environmental art, feedback analysis, and performance tooling after the first pilot proves useful. No plugin install, game build, or release is authorized by this plan.
