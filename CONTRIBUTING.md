# Contributing

Bug reports, accessibility fixes, and focused pull requests are welcome.

For a bug, include the affected page or output format, browser if relevant, and the failing workflow step. A screenshot helps for visual issues. Do not include tokens or private repository data.

## Before opening a pull request

Use Python 3.11 or later:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/build.py --repository YOUR_NAME/YOUR_REPOSITORY
```

For page changes, serve `dist/` locally and check pointer and keyboard controls, narrow screens, and reduced motion. For parser changes, add a small regression fixture rather than a live-network test. Keep dates and contribution counts intact, including empty days.

Describe the behavior changed and how you checked it. Generated demo files can be refreshed by the maintainer after review. Preserve the Inter license when redistributing fonts or SVGs containing the font.
