# nk-osaka-jade

<p align="center">
  Osaka Jade in a Catppuccin-style 26-slot palette.
</p>

<p align="center">
  <a href="https://github.com/nicognaW/nk-osaka-jade/stargazers"><img src="https://img.shields.io/github/stars/nicognaW/nk-osaka-jade?style=for-the-badge"></a>
  <a href="https://github.com/nicognaW/nk-osaka-jade/issues"><img src="https://img.shields.io/github/issues/nicognaW/nk-osaka-jade?style=for-the-badge"></a>
  <a href="https://github.com/nicognaW/nk-osaka-jade/graphs/contributors"><img src="https://img.shields.io/github/contributors/nicognaW/nk-osaka-jade?style=for-the-badge"></a>
  <a href="https://github.com/nicognaW/nk-osaka-jade/blob/main/LICENSE"><img src="https://img.shields.io/github/license/nicognaW/nk-osaka-jade?style=for-the-badge"></a>
</p>

`nk-osaka-jade` brings Osaka Jade to Kitty, Zed, Lazygit, fzf, Chrome, and Codex from one source palette.

## Credits

- Original Osaka Jade theme: [Justikun/omarchy-osaka-jade-theme](https://github.com/Justikun/omarchy-osaka-jade-theme)
- Port system, palette model, and template references: [Catppuccin](https://github.com/catppuccin)

## Note

This project is based on the original Osaka Jade theme, but the full 26-slot palette was designed in this repo with Codex GPT-5.4.

That means some colors are intentionally different from the original theme.

## Targets

- Kitty
- Zed
- Lazygit
- fzf
- Chrome
- Codex

## Files

- `palette.json`: source palette
- `templates/`: Whiskers templates
- `dist/`: generated outputs

## Build

```bash
python3 scripts/validate_palette.py
python3 scripts/build.py
```

Or with `just`:

```bash
just validate
just build
```

## Install

- Kitty: include `dist/kitty/osaka-jade.conf`
- Zed: copy `dist/zed/osaka-jade.json` into your themes folder
- Lazygit: use `dist/lazygit/osaka-jade.yml`
- fzf: source `dist/fzf/osaka-jade.sh`
- Chrome: load `dist/chrome/` as an unpacked theme
- Codex: import `dist/codex/osaka-jade.codex-theme`

## License

MIT
