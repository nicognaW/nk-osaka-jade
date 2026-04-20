# nk-osaka-jade

Osaka Jade extended to a Catppuccin-compatible 26-slot palette and shipped across Kitty, Zed, Lazygit, fzf, and Chrome from a single source of truth.

## Repo Layout

- `palette.yml`: single-source palette definition for the `osaka-jade` dark flavor
- `templates/`: Whiskers templates adapted from the upstream Catppuccin ports
- `dist/`: generated installable artifacts
- `scripts/build.py`: renders `dist/` via `whiskers` using Osaka Jade color overrides
- `scripts/validate_palette.py`: validates palette shape and contrast
- `docs/`: rationale and installation notes

## Commands

```bash
python3 scripts/validate_palette.py
python3 scripts/build.py
```

If you have `just` installed, the same flows are wrapped in `just validate` and `just build`.

## Status

This implementation follows RFC 1’s Whiskers-based workflow against the cloned Catppuccin reference ports. Because current Whiskers only exposes the four built-in Catppuccin flavors, Osaka Jade is rendered as a full override of the dark `mocha` flavor while keeping Osaka Jade as the repo’s source-of-truth palette and output theme name.

Detailed progress against RFC 1 is tracked in [docs/rfc-1-status.md](/Users/nk/dev/src/nk-osaka-jade/docs/rfc-1-status.md).
