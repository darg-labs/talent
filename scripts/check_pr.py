"""Check a pull request to the directory: the page, and the author's eligibility.

Usage: python -I scripts/check_pr.py <pr-checkout-dir> <author-login> <changed-file>...
Reads public GitHub data with GITHUB_TOKEN (read-only). Exits 1 on any problem.
"""
from __future__ import annotations

import io
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from entry import validate  # noqa: E402

ORG = "darg-labs"
API = "https://api.github.com"


def get(url: str, raw: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": "darg-labs-talent-check",
                                               "Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(API):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    return data if raw else json.loads(data)


def has_uploaded_avatar(avatar_url: str) -> bool:
    """GitHub's default avatar is an identicon: one colour on a light grey background."""
    from PIL import Image

    sep = "&" if "?" in avatar_url else "?"
    img = Image.open(io.BytesIO(get(f"{avatar_url}{sep}s=128", raw=True))).convert("RGB")
    colours = img.getcolors(maxcolors=4096)
    return colours is None or len(colours) > 2


def eligibility(login: str) -> list[str]:
    problems: list[str] = []
    try:
        hits = get(f"{API}/search/users?q={urllib.parse.quote('user:' + login)}")
    except urllib.error.HTTPError as exc:
        return [f"GitHub reports the account '{login}' as unavailable ({exc.code})"]
    if hits.get("total_count", 0) == 0:
        return [f"GitHub does not list the account '{login}' publicly"]
    user = get(f"{API}/users/{urllib.parse.quote(login)}")
    if not (user.get("name") or "").strip():
        problems.append("profile: set a display name at https://github.com/settings/profile")
    if not (user.get("bio") or "").strip():
        problems.append("profile: add a bio at https://github.com/settings/profile")
    socials = get(f"{API}/users/{urllib.parse.quote(login)}/social_accounts")
    if not any((user.get(k) or "").strip() for k in ("location", "company", "blog")) and not socials:
        problems.append("profile: add a location, company, website or social account")
    if not has_uploaded_avatar(user["avatar_url"]):
        problems.append("profile: upload a profile picture (the default generated pattern doesn't count)")
    q = urllib.parse.quote(f"org:{ORG} is:pr is:merged author:{login}")
    merged = get(f"{API}/search/issues?q={q}&per_page=1").get("total_count", 0)
    if not merged:
        wall = get(f"https://raw.githubusercontent.com/{ORG}/.github/main/profile/README.md", raw=True)
        if f'alt="{login}"'.lower().encode() not in wall.lower():
            problems.append("no merged pull request in a darg-labs project yet, "
                            "and not on the org contributor wall")
    return problems


def main(argv: list[str]) -> int:
    root, author, changed = Path(argv[1]), argv[2], argv[3:]
    problems: list[str] = []
    own = f"people/{author.lower()}.md"
    for name in changed:
        if name != own:
            problems.append(f"{name}: a pull request may only add, change or remove {own}")
    path = root / own
    if own in changed and path.exists():
        problems += validate(path, author)
    if own in changed:
        problems += eligibility(author)
    for p in problems:
        print(f"::error::{p}")
    if not problems:
        print(f"OK: {own} and the eligibility of {author}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
