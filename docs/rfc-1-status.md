# RFC 1 Status

This document records the current status of [RFC 1](../rfcs/rfc-1.md) against the repository as implemented today.

## Summary

RFC 1 is partially complete.

The repository has been rebuilt around the RFC's intended workflow:

- the reference workspace was cloned to `/Users/nk/dev/src/osaka-jade-research`
- Whiskers was installed from the cloned upstream source
- Catppuccin palette/style/template references were reviewed
- Osaka Jade source colors were extracted from the upstream `kitty.conf`
- this repo now builds generated outputs from Whiskers templates

The remaining gaps are in validation and polish, not basic implementation scaffolding.

## Scope Notes

- The RFC listed `catppuccin-ghostty` and `catppuccin-neovim` as optional references.
- Those optional references were later dropped from active scope because the target apps for v1 are Kitty, Zed, Lazygit, fzf, and Chrome.

## RFC §10 Checklist

- [x] `palette.json` with all 26 colors exists in [palette.json](../palette.json)
- [ ] every slot justified in [docs/palette-rationale.md](./palette-rationale.md)
- [x] `just build` / `python3 scripts/build.py` regenerate [dist](../dist)
- [ ] all five apps themed, installed, and daily-driven for one full work week without issue
- [ ] contrast audit passes as a completed RFC deliverable
- [ ] README has installation instructions per app
- [ ] README has one screenshot per app
- [ ] repo published in the intended namespace

## Implementation Completed

- setup phase completed with the reference workspace
- understanding phase completed across Whiskers, Catppuccin palette/docs, and the five target app templates
- single dark `osaka-jade` palette defined in [palette.json](../palette.json)
- Whiskers-based generation implemented in [scripts/build.py](../scripts/build.py)
- validation script implemented in [scripts/validate_palette.py](../scripts/validate_palette.py)
- source templates implemented for Kitty, Zed, Lazygit, fzf, and Chrome in [templates](../templates)
- generated artifacts committed under [dist](../dist)
- CI scaffold added in [build.yml](../.github/workflows/build.yml)

## Remaining Work

- finish per-slot rationale in [docs/palette-rationale.md](./palette-rationale.md) so it fully matches the RFC standard
- complete app-by-app runtime verification in Kitty, Zed, Lazygit, fzf, and Chrome
- add screenshot coverage under [docs/screenshots](./screenshots)
- complete contrast/readability audit as a tracked deliverable
- daily-drive the theme for one full work week
- fold screenshot-based findings back into the palette and templates if needed

## Important Upstream Drift

RFC 1 could not be followed literally in every detail because upstream changed:

- `cargo install whiskers` is stale; current Whiskers had to be installed from the cloned upstream source
- some paths and repo names referenced in the RFC no longer match current upstream layouts

## Current Assessment

Current state is:

- implemented
- locally buildable
- partially validated
- not yet complete per RFC 1's definition of done
