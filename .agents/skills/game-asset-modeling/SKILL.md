---
name: game-asset-modeling
description: Design, build, refine or audit Verdant Trails expeditions, playable off-road terrain and game-ready 3D vehicles for browser games. Use for map treatments, watershed blockouts, obstacle design, Blender or procedural assets, GLB and collider checks, and in-engine evidence.
---

# Game Asset Modeling

Pin the requested branch, playable baseline, loader conventions, units and rig or terrain sources. Respect the requested stopping point. A treatment ends at step 1. A skill edit changes instructions and helpers only. A proof section, private candidate and live release are separate scopes. Preserve approved assets, controls, physics, saves and unrelated maps.

## Maps

Follow the [builder checklist](references/map-iteration.md#builder-checklist) in order on a new expedition or major rework. For an isolated repair, use the affected checks in context. Keep one ledger from plan to candidate.

1. **Treatment.** Explain the land, water, road purpose and damage. Record how real references change the work. Mark approach, crux, exit, active tire work, rests and recovery in the [expedition design](references/expedition-design.md) and [example ledger](references/route-ledger.example.json).
2. **Block out the whole landscape, then build one playable section.** Shape the watershed, ridges, tributaries, valley floor, slopes and skyline together before detailed road work. Fit the road to them. Build the hardest design question in the actual game on real wheel support. For Hanging Meadows use The Keel, its approach and exit, and the waterfall reveal. Apply the [single internal stop/go check](references/map-iteration.md#stop-or-go) before scaling up. Fix structural misses yourself.
3. **Build the route and compare it with the treatment.** Carry the proof's standard across distinct landforms. Mix sustained crawls, sharp individual moves and real rests. Compare planned and measured spans, [full-width contact, shoulders and rig proportions](references/terrain.md). Leave line choice and difficulty to players. Do not drive, replay or solve lines.
4. **Verify the playable candidate.** Use the [candidate checklist](references/handoff.md#playable-map-candidate) for recovery, saves, feedback, browser performance and evidence from the exact revision. Report omissions. Design approval gives no authority to deploy.

Use native terrain tools for connected ground. Use Blender for a distinctive form whose silhouette or construction needs it. Consult the [worked failures](references/terrain.md#worked-failures) when a compelling scene hides a weak crossing or trial.

## Vehicles

Read [vehicles](references/vehicles.md). Inspect a proportioned bare shell before multiplying parts. Prefer Blender for shaped panels, glazing and pivots. Script repeatable fixtures, variants and checks. Preserve the runtime rig unless explicitly changing it. Follow the [asset handoff](references/handoff.md) for exports and in-engine proof.
