# Map-first pilot: carry the treatment into the playable road

**Decision record · 2026-12-17 · Proposed workflow, not a release or implementation.** Prioritize map authoring over new vehicle tooling or physics work. This is a companion to the [Blender workflow research](blender-skills-build-efficiency.md) and the existing [Expedition Design](../../.agents/skills/game-asset-modeling/references/expedition-design.md) and [Low-Cost Map Iteration](../../.agents/skills/game-asset-modeling/references/map-iteration.md) workflows. No new approval ladder.

## What failed

A compelling treatment described where the player would go and what the road would demand. A build could keep the scenery, station names and encounter count while losing the demand in the geometry. Long Ascent II reached Spruce Camp before the weakest rig felt seriously challenged. The problem was not a shortage of trial labels. At Boulder Wash, a rough center coexisted with a long, forgiving strip. Calling the wash “dramatic,” adding rocks in screenshots, or counting its approach as active terrain would not have caught the miss. [Private hardening record](https://github.com/charlie-hydrants/PROJECT-COLORADO/blob/preprod/long-ascent-ii-trial-rebuild/preproduction/long-ascent-ii-trial-rebuild.md)

## One handoff, updated in place

| Stage | What must carry forward | What does not count as evidence |
| --- | --- | --- |
| **Idea → treatment** | Why this road exists, what shaped or damaged it, and the drive we can't already get on another map. Pick distinct chapter identities, a consequence-bearing early encounter and views worth arriving at. Build from real landforms and driving references, not a list of obstacle names. | A mood board alone, a scene count, or a premise that would work with any terrain swapped in. |
| **Treatment → route ledger** | Mark each important promise on the plan/profile. For every major trial, record stable chapter/trial IDs, geological cause, approach/crux/exit, where the actual driving work starts and ends, the wheel-placement or clearance consequence, and the in-game view that should show it. Mark dimensions as estimates. Tag true short features and intentional rest sections rather than inflating the trial count. | Total station length as a proxy for challenge. “Make it harder” with no physical mechanism. Repeating one rock section at different lengths and calling it variety. |
| **Ledger → proof chapter** | In the real runtime, build one small opening chapter with a sustained crawl, a physically different constraint, a recovery space and a memorable view. Capture it at parked-rig scale. Inspect the road, terrain contact and shoulders together, including entry/crux/exit. Compare against the ledger before dressing the rest. | A Blender beauty render, a parked rig on render-only geometry, or a static test presented as proof that every rig clears it. |
| **Proof → whole map** | Reuse the workflow and verified asset infrastructure, not the opening chapter's shapes. Build each chapter's distinct driving and visual identity. Update ledger estimates from actual geometry or mark them unmeasured. Sample the worst suspected misses and check pacing and varied trial length across the route. | One strong demo section used as proof for unbuilt chapters. An impressive finale used to excuse an empty opening. |
| **Whole map → review** | Keep a promise/evidence/exception list next to the exact candidate revision. Show what survived from the treatment, what changed for a geological or technical reason, and what is still unresolved. Share actual engine views and clearly label private vs. live. | An album from a different export, the old treatment relabeled as in-game proof, or a pass/fail difficulty score inferred from static samples. |

## What a builder gets instead of adjectives

**Example: Boulder Wash**

- **Promise:** a sustained rockslide fan whose shape changes which tire is loaded; not a flat road with one pile in its middle.
- **Mechanism:** buried toe at entry, oblique moving mid-fan, projecting slabs at the exit. Use connected relief and partially embedded material; not three copies of a tile. Keep a real place to straighten or recover, but distinguish it from an uninterrupted easy shoulder.
- **Scale:** take the available wheelbase, track and clearance ranges into account for believable proportions. Keep relief large enough to matter from cab height and vary the approach angles. Don't infer passability from the proportions or prescribe a “wrong line.”
- **Evidence:** same-revision cab and oblique views, cross-sections through actual tire-contact geometry, and a paired full-width static screen. Historical scan: longest forgiving strip 44 m → 6 m, and sampled stations with no forgiving offset 0 → 36 of 92. These numbers are a worked example, not release targets or difficulty scores. Inspect why the strip exists instead of editing the terrain to win a metric.
- **If it misses:** rework the physical profile or contact surface, then capture the affected stations again. More scenery or a renamed trial isn't a fix.

## Features, obstacles, trials and longer rigs

- A **feature** is a distinct thing in the world: a bank-attached rock nose, a wash, or a washed-out bridge lip. It may be scenery, a landmark, or physical geometry; don't count it as a driving challenge just because it appears in an album.
- An **obstacle** is the physical constraint a driver must negotiate: a diagonal breakover, asymmetric tire support, or a turn with a rear-swing consequence. A single short obstacle can be harrowing and deserve its own moment.
- A **trial** is the sustained sequence of decisions through the approach, obstacle or linked obstacles, and exit. Most major trials should do real work for longer than a normal rig, but don't pad them to match the Lincoln. Alternate demands and lengths; a long trial should evolve rather than repeat a tile. Keep existing names/IDs where feedback and saves depend on them.

**Freeze a roster envelope at treatment sign-off.** Record the roster/build and any explicit all-vehicle requirements. Use a normal stock-length rig for pacing and scale, the longest wheelbase for crests and turns, the widest rig for side clearance, and the low-clearance or long-overhang case for lips and exits. These can be different vehicles. Record width, wheelbase, overhangs and clearance separately from the runtime rig; overall length alone cannot predict fit. Do not assume giant tires or lockers are available to clear a mandatory section.

**Treat each new stretch rig as a targeted change, not an automatic map rewrite.** Check entrances and recoveries, the tightest turn/reversing pad, sharp crests and ditches, and bounded structures or pinch points where the changed dimension matters. Inspect turning space and tail swing for the stretched Lincoln or six-door Excursion, and breakover at the actual wheelbase; don't just compare body bounding boxes. Do it from dimensions, parked scale views and contact sections, not by driving lines. Static evidence flags a geometry conflict; it cannot certify clearance in motion.

- Where the brief already promises access for every vehicle, keep that promise. Enlarge a setup/recovery pocket, reshape a local transition, or provide a clearly marked terrain-plausible alternative with its own driving demand if necessary. Keep the signature obstacle rather than flattening or widening the whole route. Don't silently create a trivial bypass.
- A clearly labeled optional trial can favor a particular rig. Don't quietly reclassify a mandatory bottleneck as optional or silently extend the roster contract. If the new extreme rig and the original map brief genuinely conflict, surface that decision with the specific feature and dimension instead of generalizing the exception to every map.
- Add ledger fields for `feature → constraint → trial`, access policy (mandatory/all-vehicle or optional/specialist, as specified), reference rigs, dimensions/thresholds, and exceptions. Capture only the affected items when a vehicle extends one of the limits.

## Decision rules for the next pilot

- **Let the builder self-correct.** One internal proof chapter is a stop/go decision for expanding the map, not another user checkpoint. Ask only when a change would alter the approved premise, scope or vehicle envelope. Do not burn time solving lines. Players decide what is too hard; we still owe them geometry that visibly offers a real trial.
- **Make the early evidence cheap.** Use the existing ledger and terrain screen with pinned camera, stations and runtime revision. Test the process against the known weak Long Ascent II opening and a stronger Broken Mesa section. Then apply it to the next separately authorized chapter. Re-capture changed trials and one overview, not an entire gallery.
- **Measure a useful result.** Did the process catch the known weak opening or a render/collider mismatch? How many rounds until the opening actually matched the treatment? Which major promises survived into the build? Record time and corrections on equivalent scope; record allowance only if metered. A routine that adds reporting but catches nothing doesn't earn a permanent step.
- **Scope:** no rollout, new map build, changes to live terrain, physics, or automatic routing of agents are authorized by this note.
