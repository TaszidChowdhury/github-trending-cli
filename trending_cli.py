#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import argparse


def fetch_trending(language="python", since="daily"):
    """Fetch trending repositories for a given language and time range."""
    url = f"https://github.com/trending/{language}?since={since}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to fetch trending repositories (status {response.status_code})")
        return []
    soup = BeautifulSoup(response.text, "html.parser")
    repo_list = []
    for repo_item in soup.find_all("article", class_="Box-row"):
        # repository name is in the href of the h2/a tag (e.g., /owner/repo)
        repo_name = repo_item.h2.a.get("href").strip("/")
        # description
        desc_tag = repo_item.p
        description = desc_tag.get_text(strip=True) if desc_tag else ""
        # star count may be in the first link with muted text
        star_link = repo_item.find("a", class_="Link--muted d-inline-block mr-3")
        stars = star_link.get_text(strip=True) if star_link else ""
        repo_list.append({"name": repo_name, "description": description, "stars": stars})
    return repo_list


def main():
    parser = argparse.ArgumentParser(description="Fetch trending GitHub repositories for a specified language.")
    parser.add_argument("language", nargs="?", default="python", help="Programming language to fetch trending repos for (default: python)")
    parser.add_argument("--since", choices=["daily", "weekly", "monthly"], default="daily", help="Trending period (default: daily)")
    args = parser.parse_args()
    repos = fetch_trending(args.language, args.since)
    if not repos:
        print("No repositories found or failed to fetch.")
        return
    print(f"Top trending repositories for {args.language} ({args.since}):")
    for i, repo in enumerate(repos, 1):
        line = f"{i}. {repo['name']}"
        if repo['stars']:
            line += f" - {repo['stars']} stars"
        print(line)
        if repo['description']:
            print(f"    {repo['description']}")


if __name__ == "__main__":
    main()
