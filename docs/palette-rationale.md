# Palette Rationale

`osaka-jade` keeps Osaka Jade's original background and foreground anchors, then fills the Catppuccin 26-slot contract with a restrained cool-biased ramp.

## Anchors

- `base` is the original Osaka Jade background: `#111C18`
- `text` is the original Osaka Jade foreground: `#C1C497`
- `red` comes directly from the source `color1`
- `green` uses the brighter source green `color10` so semantic success states hold up better in UI ports
- `yellow`, `teal`, and `sky` map directly to the strongest semantically stable Osaka Jade ANSI accents

## Neutrals

The neutrals are a jade-tinted dark ramp rather than neutral gray. `crust` and `mantle` stay close to the base to preserve the dense terminal feel; `surface*` and `overlay*` then step upward for panel, selection, and muted-text use.

## Warm Family

- `rosewater` and `flamingo` are soft warm accents to avoid breaking the cool character
- `peach` is the primary numbers/constants accent and the one intentionally warmer slot
- `maroon` is a quieter companion to the bright diagnostic red

## Cool Family Adjustments

- `pink` keeps Osaka Jade's existing magenta-pink
- `mauve` is shifted toward a usable editor-keyword violet
- `blue` and `sapphire` are deliberately slate/cyan-leaning instead of saturated royal blues, because Osaka Jade's original blue slots are too green-biased for Catppuccin-style semantic reuse
- `lavender` is dusty and cool so it reads as a companion accent rather than a bright novelty color

## Slot Decisions

| Slot | Decision |
|---|---|
| `text`, `base` | direct from source foreground/background |
| `red`, `green`, `yellow`, `teal`, `sky` | direct or near-direct source mappings |
| `pink` | direct from source magenta |
| `mauve`, `blue`, `sapphire`, `lavender` | redesigned to restore Catppuccin semantic separation |
| `rosewater`, `flamingo`, `maroon`, `peach` | newly designed warm family |
| `crust` through `overlay2`, plus `subtext0` and `subtext1` | newly designed jade-tinted neutral ramp |
