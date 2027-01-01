"""Refresh the marked statistics in the profile README from public GitHub data."""

import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

README = Path(__file__).resolve().parents[1] / "README.md"

USER = "wersennyy"
API = "https://api.github.com"


def get(path):
    headers = {
        "User-Agent": "wersennyy-profile",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(API + path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def update_section(markdown, repositories, stars, followers, stamp):
    """Leave every part of the README outside the two markers untouched."""
    start, end = "<!-- stats:start -->", "<!-- stats:end -->"
    before, _, rest = markdown.partition(start)
    _, marker, after = rest.partition(end)
    if markdown.count(start) != 1 or markdown.count(end) != 1 or not marker:
        raise ValueError("Expected one pair of ordered stats markers in README.md")
    if not all(type(count) is int and count >= 0 for count in (repositories, stars, followers)):
        raise ValueError("Expected non-negative GitHub counts")

    repo_label = "repository" if repositories == 1 else "repositories"
    star_label = "star" if stars == 1 else "stars"
    follower_label = "follower" if followers == 1 else "followers"
    summary = (
        f"**{repositories}**&nbsp;public {repo_label} · "
        f"**{stars}**&nbsp;{star_label} on my projects · "
        f"**{followers}**&nbsp;{follower_label}"
    )
    note = f"Public snapshot · GitHub REST API · updated {stamp} UTC"
    return f'{before}{start}\n\n<span title="{note}">{summary}</span>\n\n{end}{after}'


def main():
    user = get(f"/users/{USER}")
    repos = []
    page = 1
    while True:
        batch = get(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(
            repo for repo in batch if not repo["private"] and repo["owner"]["login"].lower() == USER
        )
        if len(batch) < 100:
            break
        page += 1
    # Stars on the user's own public, non-fork repositories.
    stars = sum(repo["stargazers_count"] for repo in repos if not repo["fork"])
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    original = README.read_text(encoding="utf-8")
    updated = update_section(original, user["public_repos"], stars, user["followers"], stamp)
    if original != updated:
        README.write_text(updated, encoding="utf-8")
        print("Updated public profile statistics.")


if __name__ == "__main__":
    main()
