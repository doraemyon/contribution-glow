# Troubleshooting

## The demo still shows someone else's activity

Run **Actions → Build contribution calendar → Run workflow** in your own repository. The template includes demo assets so it has a preview before the first build. A successful build replaces them. Check `glow.json` and the optional `GLOW_USERNAME` repository variable if the wrong account persists.

## Images work, but the page is missing

Select **Settings → Pages → Source → GitHub Actions**, then run the workflow again. The build intentionally skips deployment while Pages is disabled or configured to publish from a branch. Open `EMBED.md` again after rebuilding to get image links that open your page.

## Permission denied while committing

Check the failed step in Actions. The workflow declares `contents: write`, but an organization policy or a protected branch may override it. Allow this workflow to commit generated files under your repository's policies. Do not paste a broad personal token into the workflow to bypass an unfamiliar restriction.

For a fork, enable Actions on the fork first. Template copies normally need no additional secrets.

## The number differs from GitHub

This project fetches the calendar as an unsigned visitor. Compare it with your profile in a signed-out window. Private details are inaccessible; anonymized private contribution counts may be visible if your GitHub profile settings expose them. GitHub may also take time to update activity, and this project refreshes daily rather than live.

Check the page's **Updated** timestamp or `data/contributions.json`. GitHub's README image cache can take additional time to refresh. Generating files with the Actions bot does not count as a contribution by you.

## A refresh failed

The parser requires a complete, continuous calendar with valid counts and levels. It refuses partial HTML, login pages, and malformed responses. Fetching is retried three times. If there is a valid saved snapshot for the same account, the scheduled build keeps that snapshot and its original timestamp and emits a warning.

Without a matching snapshot, the build fails and the previous deployment remains in place. Review the run log and try again later. If GitHub has changed its markup, open an issue with the error message and account name; never include credentials.

## Animation or hover is missing in my README

GitHub displays the calendar as an image. Day tooltips, keyboard navigation, and per-cell hover require the standalone page. Some image renderers suppress SVG animation; try the GIF snippet in `EMBED.md`. Use static SVG if you prefer no motion. OS reduced-motion settings suppress the pulse on the standalone page.

## Can I use this in a private repository?

The default instructions target public repositories. Private image URLs are unsuitable for a public profile, and Actions or Pages availability may depend on your plan. Use a public copy for the documented setup.
