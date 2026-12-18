# Verdant Tools

Private home for Verdant Trails agent planning, reusable skills, and their checks. Game code, assets, playable maps, and releases stay in [PROJECT-COLORADO](https://github.com/charlie-hydrants/PROJECT-COLORADO).

## Start here

- [Game Asset Modeling skill](.agents/skills/game-asset-modeling/SKILL.md)
- [Four-step map builder checklist](.agents/skills/game-asset-modeling/references/map-iteration.md#builder-checklist)
- [Planning and next pilot](docs/agent-planning.md)
- [Map workflow research](docs/research/idea-to-playable-map-handoff.md)
- [Blender research and decision record](docs/research/blender-skills-build-efficiency.md)

The initial snapshot is from [PROJECT-COLORADO tooling commit 0dc74e3](https://github.com/charlie-hydrants/PROJECT-COLORADO/commit/0dc74e3c649f4b35f0d568168244e179f3d6d1f4). To use the skill in a game checkout, explicitly bring in or point the builder to the version it should use; creating this repo does not install the skill in other checkouts.

Run the ledger tests from the skill directory:
```sh
python -m unittest discover -s scripts -p 'test_*.py'
```
