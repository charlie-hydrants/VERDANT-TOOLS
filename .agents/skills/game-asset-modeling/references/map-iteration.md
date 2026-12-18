# Map iteration

## Builder checklist

Keep this checklist beside the same station ledger throughout the job. Mark missing evidence explicitly. Stop at the requested scope. Run helper examples from the skill directory with paths to your own records.

### 1. Treatment

- [ ] Pin the baseline and locate the map registry, road and wheel-support samplers, camera settings, roster and prior evidence.
- [ ] Complete the [treatment record](expedition-design.md). Trace geology, drainage, road history and reference decisions into the plan, grade profile and chapter promises.
- [ ] Record a meaningful opening, obstacle anatomy, estimated active spans, rests, access, recoveries and planned player views. Save the treatment ledger before replacing estimates.
- [ ] Pick the section most likely to expose the design's central risk. State the physical demand and what the driver should see, from where and when.

### 2. Whole landscape and one playable section

- [ ] Rough in the entire catchment and skyline using the [landscape procedure](terrain.md#landscape-first). Check contours with the road hidden. Move the alignment where the valley disagrees. Then shape the crossing, road cuts and fills.
- [ ] Build one representative section, approach through exit, on the game's actual terrain and collision. Include setup, recovery and the promised reveal. Plain materials suffice. Park stock rigs on the real support surface. Use normal player cameras at game settings.
- [ ] For Hanging Meadows, use [the R1 plan](https://github.com/charlie-hydrants/PROJECT-COLORADO/tree/bf753907d965ea7aeb165e23aad2b1063e5b6dbd/preproduction/hanging-meadows) as intent. Block River Bend through Plank Light (2,460–3,187 m), including the ford, The Keel (2,710–2,978 m), saddle, lawn and bridge. Show the fin becoming a recess. Capture the falls from the approach and climb, then park at The Window around 4,240 m and look west across the near cascade toward 2,790 m. Include enough opposite terrain to test this view now. Confirm the road and falling water can be distinguished at normal field of view and draw distance.

#### Stop or go

Make **one internal decision** before multiplying the work. Record the revision, evidence links, finding and fix for each row. Stop expansion if any required evidence is missing. No review meeting is required. Use one line per finding in the ledger.

`Revision | station / view | evidence | expected vs observed | STOP or GO | repair / deferred detail | recheck`

| Evidence required | Pass when | Stop and correct when |
| --- | --- | --- |
| One annotated overhead of the whole blockout with north, scale, ridges, tributaries, flow arrows, valley floor, road, crossings and camera stations | Water has a source and outlet or explained sink. The road follows plausible land. | Water jumps a divide, floats, dead-ends without cause or the hills simply outline the road. |
| One terrain section through a major crossing, beyond both banks and approach fills, plus the road-hidden inspection. On dry routes, section the main drainage or ridge crossing. | Actual channel bed, water, bank toes, terraces, slopes, seats and deck or ford make sense together and along the reach. | Matching slot walls begin and end at a bridge or a shoulder lacks support. |
| Normal player-camera views from **both approaches** and **downstream or across the valley**, with station and direction. Include the promised reveal from the intended direction. | The driver sees the approach, foreground constraint and intended reveal at the planned moment. | A free camera, extra zoom or higher draw distance is needed. Change alignment, intervening mass or occlusion. |
| Parked rig, matched render and wheel-support cuts at entry, crux and exit, including both shoulders | Intended changes in support exist across the actual usable width. A holding pocket ends before it could skip the crux. | Contact is missing, most of the alleged trial is ordinary ground, or an accessible easy strip continues around it. |

**STOP** on any structural miss. Repair the cause, recapture affected views or sections and update this same decision. **GO** when all rows hold. Carry nonblocking bank blends, cosmetic seams, vegetation and dressing into refinement. A seam that catches a tire or vegetation that hides the main reveal is structural. Reopen the affected comparison if later work changes it.

### 3. Route and treatment comparison

- [ ] Carry the standard of the proof to each chapter. Change the physical cause, orientation, length, axle sequence or release. Preserve deliberate quiet ground. Give the opening its own review even if the proof was later.
- [ ] Compare the [full usable width and rig proportions](terrain.md#inspect-the-actual-contact) at every trial. Capture each arm of a split. Correct genuine bypasses and render/contact discrepancies. Preserve working rests and optional challenges.
- [ ] Draw one station-aligned strip chart with planned versus measured active spans, rests and recoveries, surface or geological transitions, grade and crossfall changes, demand families and reveals. Check the first kilometre, long gaps, repeated neighboring demands and major promises lost between the plan and the mesh.
- [ ] For each ID retain the intended mechanism, observed contact, actual active intervals, evidence and disposition. Explain changes in chainage before comparing. Leave unavailable measurements blank in the notes and use `active_m: []` in the screen. Do not copy estimates into the measured record.

#### Screen the ledger

```sh
python3 scripts/screen_route.py references/route-ledger.example.json
python3 scripts/screen_route.py candidate.json --treatment treatment.json
```

Enter internal holds in `rests_m` as pairs of start and end stations. The screen rejects overlap with that trial’s active intervals. Use `active_m: []` alone for unmeasured work. For a confirmed absence add a nonempty `inactive_reason` explaining the evidence. The comparison reports unknown distance as `null` and confirmed absence as zero. Check missing or added IDs, changed bounds, demands or intervals and `shorter_than_planned`. Equal metres with moved or repeated contacts still merit inspection.

Review unioned active distance, opening and largest gaps, short spans, unmeasured IDs and adjacent repeated demands. Comparison pairs stable IDs and exposes losses even when another trial grows. Investigate changes against sections and player views. The script reads declared intervals only. It cannot test shoulder access, establish why a span changed or score difficulty. Use the [worked failures](terrain.md#worked-failures) to interpret the result.

### 4. Playable candidate

- [ ] Complete the [candidate checks and receipt](handoff.md#playable-map-candidate). Recheck the actual waterfall or other reveal with final vegetation, fog and LOD. Keep the revision and capture manifest together.
- [ ] Record corrected and unresolved items, skipped tests and what only players can judge. Keep deployment separate. Reuse matched stations, camera poses, seed and thresholds for comparisons. If comparing effort, record actual elapsed time and review rounds on equivalent work. Report usage only if metered.
