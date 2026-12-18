# Terrain and contact

## Landscape first

1. Block the whole watershed before detailed road sculpting. Use connected terrain tools for divides, ridges, tributary valleys, slopes, benches, channel beds, valley floor and distant silhouettes. Trace every reach downhill from its source through confluences to an outlet, basin or justified loss. Fit pools behind real controls and falls over a resistant lip with a receiving bed. Leave room for floodwater and deposition.
2. Fit the road to that surface. At a major crossing shape the upstream reach, both slopes, banks and channel through the downstream reach first. Cut a section across the channel and beyond the proposed seats. Let rock, sediment and erosion explain terrace shapes. Then place a ford or seat a bridge on supported rock or explained works. Check deck, approach, stream bed and abutments independently.
3. Hide road surfacing, bridge, vehicles and dressing. Inspect the bare land from overhead and across the valley. For a baked road, compare the pre-road surface or disable the corridor modifier as well. Trace contours upstream and downstream. Account for every major break with a landform or visible construction such as excavation, retaining work or a fill toe. Move the road or reshape the valley if the explanation depends on keeping a player inside. Use guardrails where credible. Keep terrain walls out of boundary enforcement.
4. Sculpt each trial into that land. Continue strata through broken faces, grade sediment from source to toe, seat roots in a bank and give ditches an outlet. Use Blender for distinctive bridge joinery, an exposed root plate or a fractured mass that warrants it. Preserve metre scale, transforms, material continuity and collider alignment. Keep editable sources, seeds and export settings.
5. Use the [single stop/go check](map-iteration.md#stop-or-go) with the actual player cameras and proof section. An overhead or free camera can explain a view but cannot establish what the driver sees.

## Inspect the actual contact

- At the approach, crux, exit and every support transition, section the rendered ground **and** the game's wheel-support surfaces across and along the road. Continue past both worn edges to plausible natural limits. Include solid rocks, separate meshes, bank tops and alternate arms. Inspect each stacked surface separately, including the gap beneath a span. Identify unsupported edges, clipping, missing contact and abrupt seams.
- Compare the full usable width, crossfall, short grades, relief and changing axle support with the treatment. Mark the first and last stations where each demand exists. Separate islands of work. Inspect beyond the biggest rock and after the first axle has left it. Count an approach or exit only while it changes the physical setup.
- For any quiet strip, record its station range, lateral offsets, entry and exit connections, intervening solids and purpose. Inspect with parked scale views and transverse sections. A wall top can be inaccessible. A catch bench can offer room to straighten, then end. A wide, connected low-demand continuation past the crux is a bypass. Reshape its underlying failure or deposit. Avoid blocking it with props or invisible barriers.
- Park the long-wheelbase case at crests, hollows and the tightest turn or reversing shelf. Compare overhang and rear swing space separately. Check the widest body and track at pinches, structures and recoveries, and the lowest clearance at lips. Inspect both approaches. Preserve the signature shape by adjusting a local transition, setup or landing. Keep mandatory access promises. Flag a real conflict with its station and dimension rather than changing global grip, requiring upgrades or quietly making the trial optional.
- Static comparisons do not certify clearance. Leave driving, route solving and balance judgments out of this workflow.

## Measure a likely flat bypass without driving

Export a regular grid of actual solid heights as `station_m,offset_m,z_m`. Here `z_m` is **elevation** (game world Y). Record offset sign and datum. Use separate grids for stacked surfaces and disconnected bands. Never fill a gap with fabricated heights. Sample finely enough to resolve the smallest relevant contact. From the skill directory, for example, run

```sh
python3 scripts/audit_sections.py sections.csv --width 1.9 --max-cross-grade 0.10 --max-long-grade 0.18
```

Set width and grade fractions for the feature and reference rig. Keep spacing and thresholds fixed across paired revisions. The script reports the longest fixed-offset band meeting the sampled limits. It misses steering, gaps between samples and solids outside the supplied surface. Inspect suspect subranges separately when a longer rest dominates. A clean screen alone cannot rule out a bypass.

## Worked failures

**Long Ascent I · Timber Bridge, around 1,031 m.** The [route record](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/e19f1ec86699c20a1d6b74e4a91e50bba84c6899/LONG_ASCENT.md) explains the creek and Hanging Falls tributary. The reported matching sheer walls at the crossing still fail the landscape check. Hide the bridge. Compare the section beneath it with the banks upstream and downstream. If both cliffs start at the road and terminate at the deck ends with no continuing rock control or excavation, **STOP** even when the water flows correctly. Rebuild the continuous banks and valley first, then seat the bridge. Repeat the section, both approaches and downstream view. A natural gorge can pass where its geology continues beyond the crossing.

**Rocks without a crawl · illustrative check.** A 140 m fan from 95–235 m promises work at 111–151 and 163–218 m with a 12 m swale. Suppose the only solid change is one cap at 144–148 m. Record those four metres. The ledger then shows 95 m planned versus 4 m observed. Check the shoulders even if the rock itself is tall. A flat accessible bench continuing past it defeats the promise. **STOP** for the missing sequence or the bypass. Embed an oblique toe, a changing middle lobe and a broken exit into the parent deposit. Preserve the swale. Reinspect full-width contact and cab views. If only one move belongs here, classify it honestly and resolve the lost major trial elsewhere in the plan.

## Compare earlier maps

| Precedent | Apply the lesson |
| --- | --- |
| [Long Ascent II](../../../../docs/research/idea-to-playable-map-handoff.md) | Check the opening through Spruce Camp for real support changes. Boulder Wash had a forgiving strip beside a rough centre. Historical sample lengths are diagnostic only. |
| [Broken Mesa](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/e19f1ec86699c20a1d6b74e4a91e50bba84c6899/field-guide/broken-mesa/index.html) | Compare Survey Bench's embedded field with Hanging Shelf's settling space. Vary how the exit loads the rear rather than cloning one alternating sequence. |
| [Cinder](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/e19f1ec86699c20a1d6b74e4a91e50bba84c6899/preproduction/cinder-trial-terrain-audit.md) | Compare the visible scour with the tops of actual solid triangles and the supported ground around it. |
| [Drumhouse Road](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/e19f1ec86699c20a1d6b74e4a91e50bba84c6899/preproduction/drumhouse-terrain-rebuild.md) | Trace the change from a few isolated moments to connected slumps, rails and spoil. Audit the ordinary ground between landmarks. |
| [Vanishing Fork](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/d183d53cf28d873bc8bc9f8e14b96b4091b51b80/preproduction/vanishing-fork/trial-authoring-and-review.md) | Carry each geological cause through both shoulders. Preserve the pocket where one decision ends and another begins. |
