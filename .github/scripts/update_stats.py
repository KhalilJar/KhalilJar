#!/usr/bin/env python3
"""Refresh assets/stats.svg + assets/stats-mobile.svg with live GitHub numbers.

Runs in GitHub Actions (daily) or locally:
    GITHUB_TOKEN=... python .github/scripts/update_stats.py

Data sources (all public information):
  * GET /users/{login}                       -> public repo count
  * GET /users/{login}/repos                 -> original (non-fork) repo count
  * GET /search/commits?q=author:{login}     -> public commits authored
  * GET /search/issues?q=author:{login} type:pr [is:merged|is:open]
Published packages are listed explicitly below so the number always matches
what is actually announced in the README.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

LOGIN = os.environ.get("PROFILE_LOGIN", "KhalilJar")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"

# Packages that are actually published and linked from the README.
PUBLISHED_PACKAGES = [
    ("npm", "dsh-termstree"),
    ("npm", "kana-desktop-shortcuts"),
    ("PyPI", "cadgb"),
]

API = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "khaliljar-profile-readme",
    "X-GitHub-Api-Version": "2022-11-28",
}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

FONT_SANS = "'Segoe UI', 'PingFang SC', 'Noto Sans SC', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"

ACCENTS = ["#5EEAD4", "#F6C177", "#7CB7FF", "#B69CFF", "#FF9BB3", "#C7E96B"]


def api_get(path: str) -> dict:
    url = path if path.startswith("http") else API + path
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.load(resp)


def collect() -> list[tuple[int, str, str]]:
    q = urllib.parse.quote(LOGIN, safe="")
    user = api_get(f"/users/{q}")
    public_repos = int(user["public_repos"])

    repos: list[dict] = []
    page = 1
    while True:
        batch = api_get(f"/users/{q}/repos?type=owner&per_page=100&page={page}")
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    original_repos = sum(1 for r in repos if not r.get("fork"))

    commits = int(api_get(f"/search/commits?q=author%3A{q}&per_page=1")["total_count"])
    pr_base = f"/search/issues?q=author%3A{q}+type%3Apr"
    merged = int(api_get(pr_base + "+is%3Amerged&per_page=1")["total_count"])
    open_prs = int(api_get(pr_base + "+is%3Aopen&per_page=1")["total_count"])

    packages = len(PUBLISHED_PACKAGES)
    npm_n = sum(1 for kind, _ in PUBLISHED_PACKAGES if kind == "npm")
    pypi_n = packages - npm_n

    return [
        (public_repos, "PUBLIC REPOS", "公开仓库"),
        (original_repos, "ORIGINAL REPOS", "原创仓库"),
        (packages, "SHIPPED PACKAGES", f"npm × {npm_n} · PyPI × {pypi_n}"),
        (merged, "MERGED PRs", "已合并的 PR"),
        (open_prs, "OPEN PRs", "上游评审中"),
        (commits, "PUBLIC COMMITS", "公开提交"),
    ]


def stats_desktop(metrics, date_str: str) -> str:
    W, H = 1280, 190
    colw = W / len(metrics)
    cells, seps = [], []
    for i, (value, label, sub) in enumerate(metrics):
        cx = colw * (i + 0.5)
        acc = ACCENTS[i % len(ACCENTS)]
        cells.append(
            f'<rect x="{cx - 15:.1f}" y="29" width="30" height="4" rx="2" fill="{acc}"/>'
            f'<text x="{cx:.1f}" y="94" text-anchor="middle" font-family="{FONT_SANS}" font-size="56" font-weight="800" fill="#F4FAFF">{value}</text>'
            f'<text x="{cx:.1f}" y="126" text-anchor="middle" font-family="{FONT_SANS}" font-size="13.5" font-weight="600" letter-spacing="2.2" fill="#7FE3D4">{label}</text>'
            f'<text x="{cx:.1f}" y="151" text-anchor="middle" font-family="{FONT_SANS}" font-size="17.5" fill="#9BB7D6">{sub}</text>'
        )
    for i in range(1, len(metrics)):
        x = colw * i
        seps.append(f'<line x1="{x:.1f}" y1="44" x2="{x:.1f}" y2="148" stroke="#FFFFFF" stroke-opacity=".08"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="KhalilJar 的 GitHub 数据面板">
  <title>KhalilJar · GitHub in numbers</title>
  <defs>
    <linearGradient id="s-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0C1A31"/><stop offset="1" stop-color="#081324"/></linearGradient>
    <radialGradient id="s-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2E7BD6" stop-opacity=".34"/><stop offset="1" stop-color="#2E7BD6" stop-opacity="0"/></radialGradient>
    <linearGradient id="s-edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6FAEFF" stop-opacity=".45"/><stop offset=".5" stop-color="#2B4D77" stop-opacity=".4"/><stop offset="1" stop-color="#7CE7D8" stop-opacity=".45"/></linearGradient>
    <pattern id="s-grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="#86B9FF" stroke-opacity=".04" stroke-width="1"/></pattern>
    <clipPath id="s-clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  </defs>
  <g clip-path="url(#s-clip)">
    <rect width="{W}" height="{H}" fill="url(#s-bg)"/>
    <rect width="{W}" height="{H}" fill="url(#s-grid)"/>
    <circle cx="150" cy="-10" r="420" fill="url(#s-glow)"/>
    {''.join(seps)}
    {''.join(cells)}
    <text x="{W / 2:.1f}" y="177" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" letter-spacing="2" fill="#5F7FA6">SYNCED {date_str} · AUTO-REFRESHED DAILY BY GITHUB ACTIONS</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="23" fill="none" stroke="url(#s-edge)" stroke-width="1.5"/>
</svg>
'''


def stats_mobile(metrics, date_str: str) -> str:
    W, H = 760, 470
    colw, rowh = W / 2, 126
    cells, lines = [], []
    for i, (value, label, sub) in enumerate(metrics):
        col, row = i % 2, i // 2
        cx = colw * (col + 0.5)
        top = row * rowh + 12
        acc = ACCENTS[i % len(ACCENTS)]
        cells.append(
            f'<rect x="{cx - 16:.1f}" y="{top + 12}" width="32" height="4" rx="2" fill="{acc}"/>'
            f'<text x="{cx:.1f}" y="{top + 70}" text-anchor="middle" font-family="{FONT_SANS}" font-size="60" font-weight="800" fill="#F4FAFF">{value}</text>'
            f'<text x="{cx:.1f}" y="{top + 98}" text-anchor="middle" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" letter-spacing="1.6" fill="#7FE3D4">{label}</text>'
            f'<text x="{cx:.1f}" y="{top + 121}" text-anchor="middle" font-family="{FONT_SANS}" font-size="18.5" fill="#9BB7D6">{sub}</text>'
        )
    for r in (1, 2):
        y = r * rowh + 10
        lines.append(f'<line x1="36" y1="{y}" x2="{W - 36}" y2="{y}" stroke="#FFFFFF" stroke-opacity=".08"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="KhalilJar 的 GitHub 数据面板">
  <title>KhalilJar · GitHub in numbers</title>
  <defs>
    <linearGradient id="sm-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0C1A31"/><stop offset="1" stop-color="#081324"/></linearGradient>
    <radialGradient id="sm-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2E7BD6" stop-opacity=".34"/><stop offset="1" stop-color="#2E7BD6" stop-opacity="0"/></radialGradient>
    <linearGradient id="sm-edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6FAEFF" stop-opacity=".45"/><stop offset=".5" stop-color="#2B4D77" stop-opacity=".4"/><stop offset="1" stop-color="#7CE7D8" stop-opacity=".45"/></linearGradient>
    <clipPath id="sm-clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  </defs>
  <g clip-path="url(#sm-clip)">
    <rect width="{W}" height="{H}" fill="url(#sm-bg)"/>
    <circle cx="120" cy="0" r="380" fill="url(#sm-glow)"/>
    <line x1="{W / 2:.1f}" y1="26" x2="{W / 2:.1f}" y2="{3 * rowh - 2}" stroke="#FFFFFF" stroke-opacity=".08"/>
    {''.join(lines)}
    {''.join(cells)}
    <text x="{W / 2:.1f}" y="438" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" letter-spacing="1.6" fill="#5F7FA6">SYNCED {date_str} · AUTO-REFRESHED DAILY BY GITHUB ACTIONS</text>
  </g>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="23" fill="none" stroke="url(#sm-edge)" stroke-width="1.5"/>
</svg>
'''


def main() -> int:
    metrics = collect()
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    desktop = stats_desktop(metrics, date_str)
    mobile = stats_mobile(metrics, date_str)

    # Only write after every network call succeeded, so a failed refresh keeps
    # the previous good SVG intact.
    (ASSETS / "stats.svg").write_text(desktop, encoding="utf-8", newline="\n")
    (ASSETS / "stats-mobile.svg").write_text(mobile, encoding="utf-8", newline="\n")
    print("stats:", ", ".join(f"{label}={value}" for value, label, _ in metrics), f"| synced {date_str}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 - Actions should surface a clear failure
        print(f"update_stats failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
