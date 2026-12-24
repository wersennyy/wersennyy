"""Refresh one local SVG from public GitHub data; retain the old card if the API fails."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from build_cards import card, text

USER = "wersennyy"
API = "https://api.github.com"


def get(path):
    headers = {"User-Agent": "wersennyy-profile", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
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
        repos.extend(repo for repo in batch if not repo["private"] and repo["owner"]["login"].lower() == USER)
        if len(batch) < 100:
            break
        page += 1
    # Stars on the user's own public, non-fork repositories.
    stars = sum(repo["stargazers_count"] for repo in repos if not repo["fork"])
    values = [(user["public_repos"], "PUBLIC REPOSITORIES"), (stars, "STARS ON MY PROJECTS"), (user["followers"], "FOLLOWERS")]
    body = text(30, 35, "PUBLIC SNAPSHOT", 13, "#8B8B96", spacing=1.5)
    for i, (value, label) in enumerate(values):
        x = 30 + i * 397
        if i:
            body += f'<path d="M{x-20} 60v92" stroke="#303038"/>'
        body += text(x, 105, str(value), 48, "#E8FF4A", 600)
        body += text(x, 142, label, 15, "#B0B0B8", spacing=.7)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    body += text(30, 187, f"GitHub REST API · updated {stamp} UTC", 12, "#8B8B96")
    card("public-activity.svg", 1200, 210, "Public GitHub activity", "; ".join(f"{label.lower()}: {value}" for value,label in values), body)
    print("Updated public profile statistics.")


if __name__ == "__main__":
    main()
