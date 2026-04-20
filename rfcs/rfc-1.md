# nk-osaka-jade: Extending Osaka Jade to Catppuccin Protocol

A plan to design the missing colors, adapt Catppuccin's port templates, and ship a single-source-of-truth theme that works across Kitty, Zed, Lazygit, fzf, and Chrome.

---

## 0. Decisions locked in before starting

| Decision | Choice | Rationale |
|---|---|---|
| Identity | Faithful to Osaka Jade (cool-biased, jade-forward) | Warm accents will be desaturated + slightly cool-shifted, not Catppuccin-warm |
| Code sourcing | Copy-paste (vendoring), not fork | One repo to maintain; upstream drift is a quarterly chore, not a subscription |
| Repo naming | `nk-osaka-jade` (GitHub) / flavor identifier TBD | Fits `nk-*` portfolio namespace; flavor name decided after palette converges |
| Flavor count | **Single dark flavor** for v1 | Latte-equivalent light variant is a fully separate design pass; defer |
| Palette contract | Catppuccin's 26-slot schema | Portable to/from the ecosystem, future upstream option stays open |
| Build tool | Whiskers CLI (standalone) | Same engine as Catppuccin ports, templates stay portable |

**Non-goals for v1:** light flavor, accent variants (14 × accent-swap matrix), ports beyond the five target apps, Catppuccin org submission.

---

## 1. Setup: clone the full reference context

Create a workspace directory and clone everything in one pass so all source material is searchable locally.

```bash
mkdir -p ~/code/osaka-jade-research && cd ~/code/osaka-jade-research

# Original theme
git clone https://github.com/Justikun/omarchy-osaka-jade-theme.git

# Omarchy itself — for theme integration context
git clone https://github.com/basecamp/omarchy.git

# Catppuccin meta + palette
git clone https://github.com/catppuccin/catppuccin.git
git clone https://github.com/catppuccin/palette.git

# Whiskers CLI (read the README + examples; also install the binary)
git clone https://github.com/catppuccin/whiskers.git
cargo install whiskers

# Port references — one per target app
git clone https://github.com/catppuccin/kitty.git     catppuccin-kitty
git clone https://github.com/catppuccin/zed.git       catppuccin-zed
git clone https://github.com/catppuccin/lazygit.git   catppuccin-lazygit
git clone https://github.com/catppuccin/fzf.git       catppuccin-fzf
git clone https://github.com/catppuccin/chrome.git    catppuccin-chrome

# Optional but useful — more port examples to crib patterns from
git clone https://github.com/catppuccin/alacritty.git catppuccin-alacritty
git clone https://github.com/catppuccin/ghostty.git   catppuccin-ghostty
git clone https://github.com/catppuccin/neovim.git    catppuccin-neovim
```

Expected directory at end:
```
~/code/osaka-jade-research/
├── omarchy-osaka-jade-theme/   # the source-of-truth palette
├── omarchy/                    # integration consumer
├── catppuccin/                 # palette definitions, style guide
├── palette/                    # palette in multiple formats
├── whiskers/                   # build tool source + docs
├── catppuccin-kitty/
├── catppuccin-zed/
├── catppuccin-lazygit/
├── catppuccin-fzf/
├── catppuccin-chrome/
├── catppuccin-alacritty/
├── catppuccin-ghostty/
└── catppuccin-neovim/
```

---

## 2. Understanding phase

Budget: **one focused afternoon**. Don't write code yet.

### 2.1 Whiskers (the build tool)

Read in order:
1. `whiskers/README.md` — quickstart and CLI surface
2. `whiskers/examples/` — real templates producing real outputs
3. `whiskers/docs/` (if exists) — template reference

Key concepts to internalize:
- Templates are **Tera** (Jinja-like) with YAML frontmatter
- Frontmatter declares which flavor(s) to render and where output goes
- A single template can produce N outputs via the **matrix** feature (one per flavor × accent)
- Color values are accessed as `{{ flavor.colors.mauve.hex }}` etc.
- Whiskers provides **color functions**: `mix`, `darken`, `lighten`, `opacity`

Verify your install works:
```bash
cd catppuccin-kitty && whiskers themes/default.tera
# Should regenerate themes/catppuccin-*.conf files
```

### 2.2 Catppuccin palette schema

The contract every port template assumes:

**14 accents** (ordered warm → cool):
```
rosewater  flamingo  pink   mauve  red      maroon
peach      yellow    green  teal   sky      sapphire
blue       lavender
```

**12 neutrals** (darkest → lightest, dark flavor):
```
crust  mantle  base  surface0  surface1  surface2
overlay0  overlay1  overlay2  subtext0  subtext1  text
```

Read `catppuccin/docs/style-guide.md` (or equivalent in the main repo) for **semantic intent** of each slot — e.g., `mauve` is typically used for keywords, `peach` for numbers, `sapphire` for variable references. This matters when designing missing colors: the role dictates the hue family more than aesthetic preference does.

### 2.3 Per-port template patterns

Open each `catppuccin-<app>/themes/default.tera` and note:

| Port | Template complexity | What it exercises |
|---|---|---|
| `catppuccin-fzf` | ~30 lines, flat `--color` string | ANSI 16 only — trivial |
| `catppuccin-kitty` | ~40 lines, key-value `.conf` | ANSI 16 + fg/bg/cursor/tab |
| `catppuccin-lazygit` | ~50 lines, YAML `theme:` section | ~6 semantic UI colors |
| `catppuccin-chrome` | JSON manifest + color array | 3–5 colors, Chrome Web Store packaging |
| `catppuccin-zed` | **~300 lines of JSON**, full UI + syntax | Every accent slot used, every surface level used |

**Zed is the acid test.** It consumes essentially the entire 26-color palette across UI chrome, syntax highlighting, terminal, git gutter, diagnostics. If your palette works in Zed, it works everywhere.

### 2.4 Osaka Jade's existing palette (extracted from kitty.conf)

```
# UI
foreground         #C1C497    (pale yellow-green)
background         #111C18    (near-black teal)
cursor             #D7C995    (warm gold)

# ANSI 16
color0  #23372B   (black)          color8  #53685B   (bright black)
color1  #FF5345   (red)            color9  #DB9F9C   (bright red, dusty)
color2  #549E6A   (green)          color10 #63B07A   (bright green)
color3  #459451   (yellow, green-bias)  color11 #E5C736   (bright yellow, proper gold)
color4  #509475   (blue, green-bias)    color12 #ACD4CF   (bright blue, pale teal)
color5  #D2689C   (magenta, pink)  color13 #75BBB3   (bright magenta, teal)
color6  #2DD5B7   (cyan, bright teal)   color14 #8CD3CB   (bright cyan, pale teal)
color7  #F6F5DD   (white)          color15 ≈ color7
```

**Observation worth flagging up-front:** several ANSI slots are aesthetically mapped rather than semantically mapped. `color3` (yellow) is green. `color4` (blue) is green. `color13` (magenta) is teal. For ANSI consumption in a terminal, this reads as "jade everywhere, occasional warm accent" — great for the terminal vibe, problematic when a Catppuccin template expects `blue` to actually be blue.

---

## 3. Gap analysis — exact slot mapping

### 3.1 Direct mappings (no design work)

| Catppuccin slot | Osaka Jade source | Hex |
|---|---|---|
| `text` | foreground | `#C1C497` |
| `base` | background | `#111C18` |
| `red` | color1 | `#FF5345` |
| `green` | color10 | `#63B07A` |
| `yellow` | color11 | `#E5C736` |
| `teal` | color6 | `#2DD5B7` |
| `sky` | color14 | `#8CD3CB` |

### 3.2 Repurposable but questionable (verify in context)

| Catppuccin slot | Candidate | Concern |
|---|---|---|
| `mauve` | color5 `#D2689C` | reads as pink, not purple — mauve should lean violet |
| `pink` | color9 `#DB9F9C` | too desaturated; Catppuccin pink is vivid |
| `sapphire` | color12 `#ACD4CF` | too pale, should be mid-blue |
| `blue` | color4 `#509475` | green-biased — may not read as blue in Zed syntax |
| `subtext1` | color8 `#53685B` | fine |

### 3.3 Missing — needs design

| Catppuccin slot | What it's for | Design direction |
|---|---|---|
| `rosewater` | warm white accent, subtle UI highlights | pale, slightly cool-shifted pink — derived from text color with warmth bump |
| `flamingo` | lighter warm accent | between rosewater and pink, coral-tinted but muted |
| `peach` | numbers, constants | the one genuinely warm accent; muted orange-gold |
| `maroon` | secondary red | darker/desaturated cousin of `red` |
| `lavender` | secondary blue / italics | violet tinged toward cool, NOT toward green |
| `mantle` | surface darker than base | slightly darker than `#111C18` |
| `crust` | darkest surface | darker still |
| `surface0`, `surface1`, `surface2` | elevation steps above base | jade-tinted greys |
| `overlay0`, `overlay1`, `overlay2` | muted text / dividers | lighter jade-greys |
| `subtext0` | secondary text | between `subtext1` and `overlay2` |

**Count:** ~13 slots need new design work, not 6 as initially estimated. The neutrals ramp is where the bulk of the work lives.

---

## 4. Design phase

### 4.1 Order of operations (critical)

Design in this sequence — each step constrains the next:

1. **Neutrals ramp first** (crust → overlay2, 9 steps)
2. **Text colors** (text, subtext1, subtext0) — must contrast against the darkest overlays
3. **Re-validate existing accents** against the new surfaces
4. **Design missing warm accents** (rosewater, flamingo, peach, maroon)
5. **Fix the questionable mappings** (mauve, pink, sapphire, blue, lavender)
6. **Whole-palette coherence pass**

### 4.2 Neutrals ramp — the 9-step surface walk

Osaka Jade's base is `#111C18`. Work in **OKLCH** space (perceptually uniform) to walk lightness evenly while keeping the jade hue.

Convert `#111C18` to OKLCH — approximately `oklch(17% 0.015 165)` (dark, low chroma, jade-teal hue).

Target ramp (lightness values, keep chroma ~0.010–0.020, hue ~160–175):

```
crust      L=11%   darkest, for deepest shadows
mantle     L=14%
base       L=17%   ← Osaka Jade's #111C18
surface0   L=22%
surface1   L=27%
surface2   L=32%
overlay0   L=42%
overlay1   L=52%
overlay2   L=62%
subtext0   L=72%
subtext1   L=82%
text       L=88%   ← pulled slightly warm toward #C1C497
```

Use `oklch.com` or a library like `culori` (JS) / `colorkit` (Python) to generate the ramp, then round to hex. Sanity-check contrast: `text` vs `base` should hit WCAG AA (≥ 4.5:1).

### 4.3 Warm accent family — coordinated HSL/OKLCH walk

Don't design these four in isolation. Pick **one warm anchor hue** and walk around it with consistent lightness + chroma.

Anchor candidate: a muted coral that doesn't fight the jade base — try OKLCH `oklch(75% 0.09 30)` (warm but low-saturation by Catppuccin standards; matches Osaka Jade's restraint).

Target set (all at similar L ≈ 75%, varying hue):

```
rosewater    hue ≈ 20°   (warmest, near text lightness)
flamingo     hue ≈ 15°   (pink-coral)
peach        hue ≈ 45°   (orange-gold, the most saturated warm)
maroon       hue ≈ 5°    (red-leaning, lower L ≈ 65%)
```

Validation check: these four placed next to existing `red #FF5345` and `yellow #E5C736` should form a coherent warm spectrum without any one color screaming for attention.

### 4.4 Fix the cool accents

| Slot | Action |
|---|---|
| `blue` | **redesign.** `color4 #509475` is too green. Target OKLCH `oklch(72% 0.10 230)` — a muted slate-blue that still feels cool-aligned with Osaka Jade's character. |
| `sapphire` | design as mid-point between the new `blue` and `sky #8CD3CB` |
| `lavender` | **redesign.** Not a color Osaka Jade has. Target OKLCH `oklch(78% 0.08 280)` — dusty violet, cool-biased |
| `mauve` | **redesign.** `color5 #D2689C` stays as `pink`. New `mauve` at OKLCH `oklch(70% 0.10 310)` — proper purple |
| `pink` | repurpose `color5 #D2689C` here; Catppuccin's pink slot matches this hex's vibrancy |

### 4.5 Design principles checklist

- [ ] Every accent has ≥ 4.5:1 contrast against `base` and `mantle`
- [ ] Every accent has ≥ 3:1 contrast against `surface1` (where text is sometimes rendered)
- [ ] Warm accents stay in the 70–80% L range; Osaka Jade is calm, warm accents shouldn't shout
- [ ] No two accents have ΔE < 10 (they need to be distinguishable in syntax highlighting)
- [ ] Neutrals ramp reads as monotonically lightening in actual use (test in a file tree)
- [ ] `text` against every surface/overlay is legible (test multi-pane Zed with dimmed inactive panes)
- [ ] Red, green, yellow remain semantically correct (diff viewers, diagnostics)

### 4.6 Tooling for the design work

- [**OKLCH Color Picker**](https://oklch.com) — primary design tool, shows contrast against arbitrary backgrounds
- **Culori** (`npm i culori`) — programmatic OKLCH ↔ hex
- [**Leonardo**](https://leonardocolor.io) — Adobe's contrast-aware palette generator, good for the neutrals ramp
- [**Contrast Ratio**](https://contrast-ratio.com) — quick WCAG checks
- **A real screenshot sheet** — mock up a terminal + Zed screen with all 26 colors labeled; iterate against this

---

## 5. Build phase

### 5.1 Repo structure

```
nk-osaka-jade/
├── README.md
├── palette.yml              # source of truth: 26 colors, 1 flavor
├── templates/
│   ├── kitty.tera
│   ├── zed.tera
│   ├── lazygit.tera
│   ├── fzf.tera
│   └── chrome.tera
├── dist/                    # generated outputs, committed for installability
│   ├── kitty/
│   ├── zed/
│   ├── lazygit/
│   ├── fzf/
│   └── chrome/
├── docs/
│   ├── palette-rationale.md # why each color is what it is
│   ├── install.md           # per-app installation
│   └── screenshots/
├── justfile                 # `just build`, `just watch`, `just validate`
└── .github/workflows/build.yml  # regenerate dist/ on palette changes
```

### 5.2 `palette.yml` shape

Follow Catppuccin's schema so templates are portable. Sketch:

```yaml
name: Osaka Jade
flavors:
  osaka-jade:
    name: Osaka Jade
    dark: true
    colors:
      rosewater: { hex: "#...", rgb: {...}, hsl: {...} }
      flamingo:  { hex: "#...", ... }
      # ... all 26 slots
```

Look at `catppuccin/palette/palette.yml` for the exact structure — mirror it precisely.

### 5.3 Template adaptation — the actual copy-paste work

For each target app:

```bash
# 1. Copy the whiskers template from the vendored Catppuccin port
cp ../catppuccin-kitty/themes/default.tera templates/kitty.tera

# 2. Edit frontmatter:
#    - Point `matrix` at single flavor `osaka-jade`
#    - Update output path to `dist/kitty/osaka-jade.conf`
#    - Remove accent matrix dimension if present

# 3. Leave the template BODY untouched initially —
#    the whole point is that our palette has the same 26 slots,
#    so {{ flavor.colors.mauve.hex }} just works

# 4. Generate and inspect
whiskers templates/kitty.tera
```

Expected per-app effort:
| App | Expected work |
|---|---|
| fzf | frontmatter edit only; 5 min |
| kitty | frontmatter edit only; 10 min |
| lazygit | frontmatter edit + verify YAML indentation; 15 min |
| chrome | frontmatter + check manifest version; 20 min |
| zed | frontmatter + audit all 300 lines for any Catppuccin-specific role semantics that don't map; 1–2 hours |

### 5.4 `justfile`

```makefile
build:
    whiskers templates/kitty.tera
    whiskers templates/zed.tera
    whiskers templates/lazygit.tera
    whiskers templates/fzf.tera
    whiskers templates/chrome.tera

watch:
    # requires `cargo install watchexec-cli`
    watchexec -w palette.yml -w templates/ -- just build

validate:
    # contrast checks, presence of all 26 slots, valid hex, etc.
    python scripts/validate_palette.py palette.yml

clean:
    rm -rf dist/
```

### 5.5 CI

Single workflow: on push, run `just build` and fail if `dist/` changed without being committed. Keeps the distributed artifacts honest.

---

## 6. Validation phase

### 6.1 Zed stress test (do this first and iterate)

1. Install the generated theme: copy `dist/zed/osaka-jade.json` to `~/.config/zed/themes/`
2. Open Zed with a real multi-language workspace — TypeScript, Rust, Python, Markdown all visible
3. Run through the checklist:
   - [ ] Keywords (mauve) readable and distinct from function names (blue)
   - [ ] Strings (green) don't blend into comments (overlay0)
   - [ ] Numbers (peach) pop against strings
   - [ ] Diff gutter: additions (green) vs deletions (red) immediately distinguishable
   - [ ] Diagnostics: errors (red), warnings (yellow), info (blue) separable in the problems panel
   - [ ] Terminal pane ANSI colors still read as Osaka Jade's character
   - [ ] Dimmed / inactive pane text stays readable

If anything fails, back to §4. Don't polish other ports until Zed is solid.

### 6.2 Screenshot sheet

Maintain `docs/screenshots/` with the same views regenerated on every palette change:
- Kitty with `ls --color`, `htop`, `lazygit`
- Zed with a known TypeScript + Rust file open
- fzf in file-finder mode
- Chrome browsing a text-heavy site
- Lazygit on a multi-branch repo

Diff screenshots visually between iterations.

### 6.3 Real-use shakeout

Before declaring v1 done, run the theme as your daily driver for **one full work week**. Edge cases — merge conflict UIs, debugger panels, PR review comments — surface only in actual use.

---

## 7. Distribution

Each app directory in `dist/` gets a README fragment explaining installation. Aggregate these into `docs/install.md`.

| App | Install path / method |
|---|---|
| Kitty | `include ~/.config/kitty/osaka-jade.conf` in `kitty.conf` |
| Zed | copy JSON to `~/.config/zed/themes/`, select via theme picker |
| Lazygit | merge via `LG_CONFIG_FILE=~/.config/lazygit/config.yml,osaka-jade.yml` |
| fzf | export `FZF_DEFAULT_OPTS="$FZF_DEFAULT_OPTS $(cat osaka-jade.fzf)"` in shell rc |
| Chrome | unpacked extension OR submit to Chrome Web Store (defer to v1.1) |

Optional: a one-line bootstrap script `install.sh` that wires everything up for Omarchy users who already have the directory conventions.

---

## 8. Timeline

| Phase | Calendar time | Active hours |
|---|---|---|
| §1 Setup | 1 evening | 1 hr |
| §2 Understanding | 1 afternoon | 3–4 hrs |
| §3 Gap analysis | (done in this doc) | 0 |
| §4 Design | 1 weekend | 6–10 hrs, iterative |
| §5 Build | 1 weekend | 4–6 hrs |
| §6 Validation | 1 work week passive | 2–3 hrs active |
| §7 Distribution polish | 1 evening | 2 hrs |
| **Total** | **~2 weeks calendar** | **~20–25 hrs focused work** |

---

## 9. Open questions to resolve as you go

1. **Flavor name.** `osaka-jade` is the obvious identifier but reads weird alongside `mocha`/`latte`/`frappe`/`macchiato`. Alternatives: `jade`, `mossgarden`, `kodama`. Decide before `palette.yml` is published.
2. **Light variant.** Punt to v1.1, but know now whether you want it — affects how you name the dark flavor (`osaka-jade-dark` vs `osaka-jade`).
3. **Zed syntax role mapping.** Catppuccin's Zed template encodes their opinion on what hue means what syntactically. Do you agree with their mapping, or does Osaka Jade's cool bias warrant re-assigning any roles (e.g., using `teal` instead of `blue` for functions)?
4. **Upstream to Catppuccin?** If v1 turns out well, the Catppuccin org accepts community flavors. Decide if that's a future goal — it affects whether you maintain strict palette schema compatibility or diverge.
5. **Omarchy integration.** Should this theme also update the existing `Justikun/omarchy-osaka-jade-theme` repo with improved hex values? (Consider: PR to Justikun offering the refined palette, independent of the Catppuccin-protocol extension.)

---

## 10. Definition of done for v1

- [ ] `palette.yml` with all 26 colors, every slot justified in `docs/palette-rationale.md`
- [ ] `just build` regenerates `dist/` cleanly with zero manual edits to outputs
- [ ] All five apps themed, installed, daily-driven for one full work week without issue
- [ ] Contrast audit passes (WCAG AA for text, AA Large for accents-on-surface)
- [ ] README has installation instructions per app + one screenshot per app
- [ ] Repo published as `nk-osaka-jade` in the `nk-*` namespace

---

*Plan prepared for nk's `nk-*` portfolio, 2026-04-20. Update as decisions shift; the sequencing in §4 is load-bearing — don't design accents before neutrals.*
