# Configuration

## Account

An empty `username` in `glow.json` selects the repository owner. For a personal repository, no account configuration is needed. Organization-owned repositories should set a personal account explicitly.

Account selection follows this order:

1. `--username` command-line argument
2. `GLOW_USERNAME` environment variable (in Actions: a repository variable of the same name)
3. `username` in `glow.json`
4. Repository owner

Repository identity comes from `--repository`, `GITHUB_REPOSITORY`, or the GitHub.com `origin` remote. HTTPS and SSH remotes are supported. No author's account is hard-coded in the generated page or embed snippets.

## Appearance

`colors` contains exactly four six-digit hex colors, in GitHub's intensity order. Default values:

| GitHub level | Color |
| --- | --- |
| 0 · no activity | `#20262e` |
| 1 | `#7ee787` |
| 2 | `#79c0ff` |
| 3 | `#e3c26e` |
| 4 | `#e8a1c0` |

Levels come from GitHub. Their count thresholds can differ between accounts, so a fixed number of contributions does not always have the same color across profiles. Dates vary the pulse timing only; they do not choose colors. Active squares stay opaque throughout the animation.

`min_width` accepts an integer from `780` to `2200`. It affects the interactive page only. On narrow screens the calendar scrolls horizontally and starts at the newest dates.

The default halo pulses roughly every 1.8–3.1 seconds. The standalone page respects reduced-motion preferences and provides a pause button. For a motion-free README, use the static SVG snippet in `EMBED.md`.

## Light and dark mode

The two README image lines in `EMBED.md` use GitHub's `#gh-dark-mode-only` and `#gh-light-mode-only` markers. Keep both lines so the image follows the viewer's selected GitHub theme, even when it differs from their operating system.

The standalone page follows the browser's `prefers-color-scheme` preference, including changes while the page is open. Backgrounds, text, empty days, buttons, tooltips, and the calendar update together. Dark colors are unchanged. Light-mode activity colors retain their hues and are darkened when needed to reach a 3.2:1 contrast ratio against white. Custom colors follow the same rule.

Each image format has a light counterpart: `contributions-light.svg`, `contributions-light.gif`, and `contributions-light-static.svg`. The default filenames remain the dark versions for existing embeds. `dist/contributions.svg` is adaptive and used by the standalone page.

## Generated files

| Path | Purpose |
| --- | --- |
| `assets/contributions.svg` | Animated SVG with an embedded Inter font |
| `assets/contributions.gif` | Animated raster alternative |
| `assets/contributions-static.svg` | SVG without pulsing animation |
| `assets/Inter-OFL.txt` | License for the font embedded in the SVG |
| `data/contributions.json` | Validated data and original fetch timestamp |
| `EMBED.md` | Image snippets generated for this repository |
| `dist/` | Pages output; built locally or in Actions, excluded from Git |

Edit `web/index.html`, `web/styles.css`, and `web/garden.js` to change the page. Files under `dist/` are overwritten at build time. Page edits and `glow.json` commits trigger the workflow; README-only edits do not.

## Local use

```sh
python -m venv .venv
# Activate the environment using your shell's usual command.
python -m pip install -r requirements.txt
python scripts/build.py --repository YOUR_NAME/YOUR_REPOSITORY
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Use `--output PATH` for a separate output directory, `--username ACCOUNT` for a different profile, or `--allow-stale` to permit a previously validated snapshot after a fetch failure. Without `--allow-stale`, a failed fetch stops the build.

## Schedule and permissions

The daily schedule is set in `.github/workflows/contributions.yml` in UTC. GitHub can delay scheduled jobs and may disable schedules in inactive public repositories. Enable the workflow in Actions if that happens. [GitHub scheduling documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

The build job needs `contents: write` to commit generated files and `pages: read` to detect whether Pages uses Actions. The deployment job needs `pages: write` and `id-token: write`. GitHub supplies the short-lived `GITHUB_TOKEN`; do not create a PAT for normal setup. Actions are pinned to full commit hashes.

Using the template creates an independent copy. It does not automatically pull future source changes from this project. Forks can use GitHub's **Sync fork** feature; review your own configuration when merging upstream changes.
