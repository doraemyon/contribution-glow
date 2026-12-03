# Contribution Glow

A contribution calendar with a soft, animated glow. Generate it in your own repository, add it to your profile README, and open the interactive version on GitHub Pages.

[Live demo](https://doraemyon.github.io/contribution-glow/) · [Use this template](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon) · [한국어](README.ko.md)

[![Contribution Glow preview](assets/contributions.gif#gh-dark-mode-only)](https://doraemyon.github.io/contribution-glow/)
[![Contribution Glow preview](assets/contributions-light.gif#gh-light-mode-only)](https://doraemyon.github.io/contribution-glow/)

The preview shows the maintainer's activity. Your first build replaces it with your own.

## What you get

- Animated SVG, animated GIF, and static SVG for your profile README.
- A standalone calendar with day details, hover effects, keyboard navigation, and a pause control.
- Light and dark themes: README images follow GitHub; the standalone page follows your device.
- Four colors tied to GitHub's activity levels: green, blue, yellow, then pink.
- A daily update workflow. No personal access token or third-party service is required.

The calendar reads activity visible on your public GitHub profile. It does not read private repository contents. README images support animation; per-day interaction is available on the standalone page. This does not replace GitHub's built-in contribution graph.

## Get started

### 1. Create your copy

Choose **[Use this template](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon)** and create a **public** repository under your account. You can use any repository name. Keep the default `main` branch for the included workflow.

The calendar uses the repository owner's username by default. To display a different account, set `username` in [`glow.json`](glow.json).

### 2. Enable GitHub Pages

In your new repository, open **Settings → Pages** and select **GitHub Actions** under **Source**.

Pages is optional if you only want README images. With Pages disabled, image generation still works and the deployment job is skipped.

### 3. Run the workflow

Open **Actions → Build contribution calendar → Run workflow**. Wait for the run to finish. After that, the calendar refreshes daily at `00:17 UTC`; scheduled runs can be delayed by GitHub.

If you fork instead of using the template, enable workflows in the Actions tab first. Repository or organization policies must allow the workflow to write generated files. See [troubleshooting](docs/troubleshooting.md) if a run is blocked.

### 4. Add it to your profile

Open **[`EMBED.md`](EMBED.md) in your own repository** after the first successful run. It contains ready-to-copy links for your account and repository.

Paste one snippet into your profile README. You can keep the rest of your introduction unchanged. A profile README lives in a public repository with the same name as your GitHub username.

## Customize

Edit [`glow.json`](glow.json) on GitHub and commit the change. The workflow rebuilds the images and page automatically.

```json
{
  "username": "",
  "colors": ["#7ee787", "#79c0ff", "#e3c26e", "#e8a1c0"],
  "min_width": 1180
}
```

| Setting | Default | Purpose |
| --- | --- | --- |
| `username` | Repository owner | GitHub account to display. Leave empty for your own account. |
| `colors` | Green → blue → yellow → pink | Four activity levels, from less to more. Empty days keep a neutral color. |
| `min_width` | `1180` | Calendar width in pixels before horizontal scrolling on the interactive page. |

See [configuration](docs/configuration.md) for account overrides, file locations, and local development.

## How updates work

GitHub Actions reads the public contribution calendar, validates the dates and counts, then renders the images and static page. The generated images and data are committed by `github-actions[bot]`; Pages receives a separate deployment artifact.

If GitHub is temporarily unavailable, an existing valid snapshot for the **same account** is kept with its original timestamp. A failed first fetch never substitutes the maintainer's activity for yours.

The site has no backend, analytics, or external font requests. A public repository using standard GitHub-hosted Linux runners and GitHub Pages can run this setup without paid services. [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · [GitHub Pages availability](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## Development

Python 3.11 or later is required. Install [Pillow](requirements.txt), then run:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/build.py --repository YOUR_NAME/YOUR_REPOSITORY
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open `http://127.0.0.1:8000/`. Contributions and review are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). The bundled Inter font is distributed under the [SIL Open Font License](fonts/OFL.txt).

Contribution Glow is an independent project and is not affiliated with GitHub.
