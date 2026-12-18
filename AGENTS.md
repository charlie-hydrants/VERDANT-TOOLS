# Verdant Tools: contributor guide

- This repo owns skills, planning, and reusable checks for authored map and asset work. PROJECT-COLORADO owns the game, canonical maps, Trailworks, and releases. A tools change does not modify or deploy the game.
- For new maps or major reworks, use the [Game Asset Modeling skill](.agents/skills/game-asset-modeling/SKILL.md) and its four-step builder checklist. For a narrow fix, run only the relevant checks. Confirm the requested scope before working in a game checkout.
- Trailworks is a player remix editor for authored foundations, not the default map builder. Keep player variants separate from canonical maps. See [agent planning](docs/agent-planning.md) for proposed interoperability, not shipped capabilities.
- For script changes, run `python -m unittest discover -s .agents/skills/game-asset-modeling/scripts -p 'test_*.py'` from the repo root. For docs-only changes, check links and scope. State what was verified; static checks do not prove a map is playable.
