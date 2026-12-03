"""Build portable README images and a static Pages site from one configuration."""
from __future__ import annotations

import argparse
from html import escape
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

import generate_contributions as generator
from render_preview import write_gif

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_COLORS = ("#7ee787", "#79c0ff", "#e3c26e", "#e8a1c0")
REPOSITORY = re.compile(r"([A-Za-z0-9][A-Za-z0-9-]{0,38})/([A-Za-z0-9_.-]{1,100})")


def load_config(path):
    config = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(config, dict) or set(config) - {"username", "colors", "min_width"}:
        raise ValueError("glow.json accepts username, colors and min_width only.")
    username = config.get("username", "")
    if not isinstance(username, str) or (username and not generator.LOGIN.fullmatch(username)):
        raise ValueError("username must be empty or a GitHub login.")
    colors = config.get("colors", list(DEFAULT_COLORS))
    if not isinstance(colors, list) or len(colors) != 4 or not all(
        isinstance(color, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", color) for color in colors
    ):
        raise ValueError("colors must contain four #RRGGBB values, from less to more.")
    width = config.get("min_width", 1180)
    if type(width) is not int or not 780 <= width <= 2200:
        raise ValueError("min_width must be an integer from 780 to 2200.")
    return {"username": username, "colors": colors, "min_width": width}


def resolve_repository(value=None):
    value = value or os.environ.get("GITHUB_REPOSITORY")
    if not value:
        remote = subprocess.check_output(
            ["git", "remote", "get-url", "origin"], cwd=ROOT, text=True
        ).strip()
        match = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)(.+?)(?:\.git)?", remote)
        value = match[1] if match else ""
    if not REPOSITORY.fullmatch(value) or value.split("/")[1] in (".", ".."):
        raise ValueError("Use --repository OWNER/REPO for a GitHub.com repository.")
    return value


def resolve_username(config, repository, override=None):
    username = override or os.environ.get("GLOW_USERNAME") or config["username"] or repository.split("/")[0]
    if not generator.LOGIN.fullmatch(username):
        raise ValueError("Invalid GitHub username.")
    return username


def default_pages_url(repository):
    owner, name = repository.split("/")
    root = f"https://{owner.lower()}.github.io/"
    return root if name.lower() == f"{owner.lower()}.github.io" else root + name + "/"


def check_pages(repository):
    """Use the workflow's short-lived token only to inspect its own Pages settings."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return False, default_pages_url(repository)
    request = Request(f"https://api.github.com/repos/{repository}/pages", headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "User-Agent": "contribution-glow/1.0",
    })
    try:
        with urlopen(request, timeout=20) as response:
            settings = json.load(response)
        url = settings["html_url"]
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError("Pages returned an invalid URL.")
        if settings.get("build_type") != "workflow":
            print("::notice::Set Settings > Pages > Source to GitHub Actions to deploy the interactive calendar.")
            return False, url
        return True, url
    except (HTTPError, URLError, TimeoutError, ValueError, KeyError) as error:
        code = getattr(error, "code", "unavailable")
        print(f"::notice::Pages is not ready ({code}). README images will still be generated.")
        return False, default_pages_url(repository)


def render_page(template, username, repository, config):
    replacements = {"USERNAME": username, "REPOSITORY": repository, "MIN_WIDTH": str(config["min_width"])}
    replacements.update({f"COLOR_{index}": color for index, color in enumerate(config["colors"], 1)})
    for key, value in replacements.items():
        template = template.replace("{{" + key + "}}", escape(value, quote=True))
    if re.search(r"\{\{[A-Z_]+\}\}", template):
        raise ValueError("An unresolved page placeholder remains.")
    return template


def embed_document(repository, branch, username, pages_url, pages_enabled):
    base = f"https://raw.githubusercontent.com/{repository}/{quote(branch, safe='')}/assets"
    lines = ["# Embed your calendar", "", f"Generated for **{username}** from `{repository}`.", "",
             "Copy a snippet into your profile README. Your existing introduction can stay as it is.", ""]
    for title, filename in (("Animated SVG", "contributions.svg"), ("Animated GIF", "contributions.gif"),
                            ("Static SVG", "contributions-static.svg")):
        light_filename = filename.replace("contributions", "contributions-light", 1)
        snippets = []
        for variant, mode in ((filename, "dark"), (light_filename, "light")):
            marker = f"#gh-{mode}-mode-only"
            image = f"![{username}'s GitHub contributions]({base}/{variant}{'' if pages_enabled else marker})"
            # GitHub's theme selector matches the anchor href, not the image src.
            snippets.append(f"[{image}]({pages_url}{marker})" if pages_enabled else image)
        lines += [f"## {title}", "", "```markdown", *snippets, "```", ""]
    if pages_enabled:
        lines += [f"[Open the interactive calendar]({pages_url}). Hover, day details and keyboard navigation work there.", ""]
    else:
        lines += ["To add the interactive page, select **Settings → Pages → Source → GitHub Actions**, then run the workflow again.", ""]
    lines += ["Keep both image lines: GitHub shows the one matching its selected light or dark theme.", "",
              "GitHub renders README images without per-cell pointer or keyboard interaction.", ""]
    return "\n".join(lines)


def build(config, repository, username, output, *, allow_stale=False, branch="main",
          pages_url=None, pages_enabled=True):
    output = Path(output).resolve()
    (output / "assets").mkdir(parents=True, exist_ok=True)
    (output / "data").mkdir(parents=True, exist_ok=True)
    cache = output / "data/contributions.json"
    snapshot = generator.refresh_snapshot(username, cache, allow_stale)
    original = generator.PALETTE
    try:
        generator.PALETTE = tuple(config["colors"])
        for theme, suffix in (("dark", ""), ("light", "-light")):
            rendered = generator.render_svg(snapshot, theme)
            (output / f"assets/contributions{suffix}.svg").write_text(rendered, encoding="utf-8", newline="\n")
            write_gif(snapshot, output / f"assets/contributions{suffix}.gif", generator.PALETTE, generator.color_index, theme=theme)
            static = ET.fromstring(rendered)
            for parent in static.iter():
                for child in list(parent):
                    if child.tag == f"{{{generator.SVG_NS}}}animate":
                        parent.remove(child)
            (output / f"assets/contributions{suffix}-static.svg").write_text(
                ET.tostring(static, encoding="unicode") + "\n", encoding="utf-8", newline="\n")
        adaptive = generator.render_svg(snapshot, "auto")
    finally:
        generator.PALETTE = original
    cache.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    dist = output / "dist"
    shutil.copytree(ROOT / "web", dist, dirs_exist_ok=True)
    (dist / "index.html").write_text(render_page(
        (ROOT / "web/index.html").read_text(encoding="utf-8"), username, repository, config
    ), encoding="utf-8", newline="\n")
    (dist / "contributions.svg").write_text(adaptive, encoding="utf-8", newline="\n")
    shutil.copy2(cache, dist / "contributions.json")
    # The font license accompanies every distributed font, including the font embedded in the SVG.
    shutil.copy2(ROOT / "fonts/OFL.txt", output / "assets/Inter-OFL.txt")
    (output / "EMBED.md").write_text(embed_document(
        repository, branch, username, pages_url or default_pages_url(repository), pages_enabled
    ), encoding="utf-8", newline="\n")
    return snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "glow.json")
    parser.add_argument("--username")
    parser.add_argument("--repository")
    parser.add_argument("--branch", default=os.environ.get("GITHUB_REF_NAME", "main"))
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--allow-stale", action="store_true")
    parser.add_argument("--check-pages", action="store_true")
    args = parser.parse_args()
    config = load_config(args.config)
    repository = resolve_repository(args.repository)
    username = resolve_username(config, repository, args.username)
    enabled, url = check_pages(repository) if args.check_pages else (True, default_pages_url(repository))
    snapshot = build(config, repository, username, args.output, allow_stale=args.allow_stale,
                     branch=args.branch, pages_url=url, pages_enabled=enabled)
    if args.check_pages and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
            stream.write(f"pages_enabled={str(enabled).lower()}\n")
    print(f"Rendered {username}: {snapshot['total']:,} contributions across {len(snapshot['days'])} days.")
    print(f"Snapshot: {snapshot['updated_at']}; output: {args.output.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        sys.exit(1)
