# Handoff and evidence

## Quick Blender audit
Use Blender in background mode, preferably on a trusted original export or with auto-execution disabled for a source file. The helper imports a GLB/glTF into an empty scene and reports world-space bounds, evaluated triangle count, source byte count and exact-name nodes. Name rules belong to the receiving game, not this skill.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 7 \
  --python scripts/inspect_asset.py -- vehicle.glb \
  --require-node Axle_F --require-node Axle_R --wheelbase Axle_F Axle_R \
  --forward-axis Y --expect-wheelbase 3.260 --tolerance 0.02 --report audit.json
```

Axis and names above are examples in **Blender after import**, not Verdant conventions. Omit wheelbase and node arguments for scenery. Use optional budgets only after checking the project baseline. The JSON is geometric evidence, not a loader, material/shader, suspension, or collider test. Follow with the exact browser runtime.

## Proof to attach to the actual candidate
- Vehicle: side, front, rear, both three-quarter views, and an in-game scale comparison. Add first-person view and a stock/largest tire or feature comparison if relevant.
- Terrain: route overview plus close evidence for each changed obstacle, using a vehicle for scale. Show entry/crux/exit on sustained trials and measured relief or sections for deep cuts/steps. Label each screenshot with actual asset/build, trial and camera, not a concept title.
- Keep an editable file or generator, provenance, exact runtime export and settings, test results, and reversible version history. A private candidate is not live.
- When shipping is requested, build from the current canonical branch. Rebuild generated pages instead of copying stale candidate pages. Verify the live launcher and actual map/vehicle, compare deployed asset/package bytes to Git, retain a rollback reference, and verify relevant feedback/telemetry locally without posting synthetic production feedback.

## Playable map candidate

Use a clean checkout of the exact private candidate. Record the Git SHA, generated package or asset hashes, map ID, build settings, browser, hardware, viewport, quality and seed. Check the project's current release instructions for applicable checks. Keep this workflow stationary. Identify and list skipped driving or solver tests, including any bundled suite you cannot run selectively.

- [ ] **Geometry and support.** Inspect finite vertices, indices, cell joins, boundaries, material/LOD swaps and collision agreement, including stacked decks. Check stationary wheel support at spawn, each practice start and recovery pad. Reset again and look for rebound, sinking, clipping or an unintended skip.
- [ ] **Persistence.** Enter Full Trail and practice via picker and links. Use isolated test saves to load, recover, resume and reload. Check checkpoint order, IDs and poses, separate progress, prior saves and an unaffected map. Keep real player saves untouched.
- [ ] **Feedback.** Inspect local or mocked serialization for the correct map, trial occupancy or nearest feature, station, current/farthest progress and recent trace fields. Compare with the picker, plan and ledger at trial boundaries and split arms. Keep the current schema. Never send synthetic reports to production.
- [ ] **Browser.** Compare cold load, time to usable spawn, frame times and errors against the pinned baseline under matched settings. Include a representative low-end browser where available. Park at a dense section and at the longest reveal. Check streaming, missing assets, fog, occlusion and draw distance. Record measurements and regressions, including any hardware coverage gap.
- [ ] **Evidence.** Attach the overview, crossing section, player views and measured trial comparisons from this candidate. Record map, station, offset, XYZ, direction, camera mode/FOV and rig for each frame. Recheck the main reveal at ordinary player settings. Recapture changed stations and affected views. Reuse unchanged poses, regenerate from the candidate and label older comparisons by revision.
- [ ] **Receipt.** Pair each promise with evidence, result, unresolved exception and next repair. Include commands, failures, omissions, what remains for players to judge and a rollback reference. Label the delivery private. Require separate deployment authorization before following the release path. No proof, design sign-off or candidate verification changes the live Site.
