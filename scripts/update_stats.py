"""Refresh the two sizes of the dark activity widget from public GitHub data."""

import json
import os
import urllib.request
from datetime import datetime, timezone

from build_cards import build_stats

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
    values = [
        (user["public_repos"], "PUBLIC REPOSITORIES"),
        (stars, "STARS ON MY PROJECTS"),
        (user["followers"], "FOLLOWERS"),
    ]
    if not all(type(count) is int and count >= 0 for count, _ in values):
        raise ValueError("Invalid public counts")
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    build_stats(values, stamp)
    print("Updated public profile statistics.")


if __name__ == "__main__":
    main()
