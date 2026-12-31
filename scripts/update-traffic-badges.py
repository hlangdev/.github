#!/usr/bin/env python3
"""Fetch official GitHub traffic views and render self-hosted SVG badges."""

import argparse
import html
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPOS = [
    ("hlangdev/h-lang", "views-h-lang.svg", "views", "#E62429"),
    ("hlangdev/hv-lang", "views-hv-lang.svg", "views", "#2563EB"),
    ("hlangdev/.github", "views-hlangdev.svg", "repo views", "#4C1"),
]

STATE_REL = Path("badges/traffic-state.json")


def fetch_traffic_views(repo: str, token: str) -> dict:
    url = f"https://api.github.com/repos/{repo}/traffic/views?per=day"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "hlangdev-traffic-badges",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"GitHub API error {exc.code} for {repo}: {body}") from exc


def merge_views(repo_state: dict, payload: dict) -> dict:
    days = dict(repo_state.get("days", {}))
    for item in payload.get("views", []):
        ts = item.get("timestamp")
        if not isinstance(ts, str):
            continue
        count = int(item.get("count", 0))
        uniques = int(item.get("uniques", 0))
        prev = days.get(ts, {})
        days[ts] = {
            "count": max(int(prev.get("count", 0)), count),
            "uniques": max(int(prev.get("uniques", 0)), uniques),
        }
    sorted_days = dict(sorted(days.items()))
    total_views = sum(entry["count"] for entry in sorted_days.values())
    return {
        "total_views": total_views,
        "first_day": next(iter(sorted_days), ""),
        "last_day": next(reversed(sorted_days), ""),
        "days": sorted_days,
    }


def text_width_px(text: str) -> int:
    # Conservative Verdana 11px width estimate matching flat shields.io spacing.
    return max(20, int(round(len(text) * 6.5)))


def render_badge_svg(label: str, value: str, color: str) -> str:
    lw = text_width_px(label) + 12
    vw = text_width_px(value) + 12
    total_w = lw + vw
    lx = lw / 2.0
    vx = lw + vw / 2.0
    esc_label = html.escape(label)
    esc_value = html.escape(value)
    aria = html.escape(f"{label}: {value}")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="20" '
        f'role="img" aria-label="{aria}">\n'
        f'  <title>{aria}</title>\n'
        f'  <linearGradient id="s" x2="0" y2="100%">\n'
        f'    <stop offset="0" stop-color="#bbb" stop-opacity=".1"/>\n'
        f'    <stop offset="1" stop-opacity=".1"/>\n'
        f'  </linearGradient>\n'
        f'  <clipPath id="r">\n'
        f'    <rect width="{total_w}" height="20" rx="3" fill="#fff"/>\n'
        f'  </clipPath>\n'
        f'  <g clip-path="url(#r)">\n'
        f'    <rect width="{lw}" height="20" fill="#555"/>\n'
        f'    <rect x="{lw}" width="{vw}" height="20" fill="{html.escape(color)}"/>\n'
        f'    <rect width="{total_w}" height="20" fill="url(#s)"/>\n'
        f'  </g>\n'
        f'  <g fill="#fff" text-anchor="middle" '
        f'font-family="Verdana,Geneva,DejaVu Sans,sans-serif" '
        f'text-rendering="geometricPrecision" font-size="110">\n'
        f'    <text aria-hidden="true" x="{lx * 10:.0f}" y="150" fill="#010101" '
        f'fill-opacity=".3" transform="scale(.1)">{esc_label}</text>\n'
        f'    <text x="{lx * 10:.0f}" y="140" transform="scale(.1)">{esc_label}</text>\n'
        f'    <text aria-hidden="true" x="{vx * 10:.0f}" y="150" fill="#010101" '
        f'fill-opacity=".3" transform="scale(.1)">{esc_value}</text>\n'
        f'    <text x="{vx * 10:.0f}" y="140" transform="scale(.1)">{esc_value}</text>\n'
        f'  </g>\n'
        f'</svg>\n'
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument(
        "--seed-file",
        action="append",
        default=[],
        metavar="REPO=PATH",
        help="Read traffic JSON from a local file instead of the GitHub API.",
    )
    args = parser.parse_args()

    seed_map: dict[str, Path] = {}
    for entry in args.seed_file:
        if "=" not in entry:
            print(f"error: invalid --seed-file '{entry}' (expected REPO=PATH)", file=sys.stderr)
            return 2
        repo_name, path_str = entry.split("=", 1)
        seed_map[repo_name] = Path(path_str)

    token = os.environ.get("TRAFFIC_STATS_TOKEN", "")
    if not seed_map and not token:
        print(
            "error: TRAFFIC_STATS_TOKEN is not set. Create a fine-grained PAT with "
            "'Administration: Read-only' on hlangdev/{h-lang,hv-lang,.github} and add it "
            "as the TRAFFIC_STATS_TOKEN Actions secret on hlangdev/.github.",
            file=sys.stderr,
        )
        return 1

    root = args.root.resolve()
    badges_dir = root / "badges"
    badges_dir.mkdir(parents=True, exist_ok=True)
    state_path = root / STATE_REL

    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {"repos": {}}

    repos_state = state.setdefault("repos", {})
    for repo, svg_name, label, color in REPOS:
        if repo in seed_map:
            payload = json.loads(seed_map[repo].read_text(encoding="utf-8"))
        elif seed_map:
            continue
        else:
            payload = fetch_traffic_views(repo, token)
        merged = merge_views(repos_state.get(repo, {}), payload)
        repos_state[repo] = merged
        value_text = f"{merged['total_views']:,}"
        svg_path = badges_dir / svg_name
        svg_path.write_text(render_badge_svg(label, value_text, color), encoding="utf-8")
        print(f"{repo}: {value_text} cumulative views ({len(merged['days'])} day(s)) -> {svg_name}")

    state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
