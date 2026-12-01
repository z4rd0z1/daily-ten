#!/usr/bin/env python3
"""Build feed.xml and index.html from the daily editions in editions/.

Each edition is one JSON file, editions/YYYY-MM-DD.json, holding at most ten
stories. This script checks every edition, then writes an RSS feed with the
last seven editions and a simple web page showing the latest one.

Run it from the repository folder with:  python3 build.py
It uses only the Python standard library.
"""

import json
import sys
from datetime import datetime, timedelta
from email.utils import format_datetime
from html import escape
from pathlib import Path

SITE_URL = "https://z4rd0z1.github.io/daily-ten/"
FEED_URL = SITE_URL + "feed.xml"
FEED_TITLE = "Daily Ten"
FEED_DESCRIPTION = "The ten most important news stories of the day, picked once each morning."
EDITIONS_IN_FEED = 7
MAX_STORIES = 10
REQUIRED_FIELDS = ("title", "summary", "why", "url", "source")

ROOT = Path(__file__).resolve().parent
EDITIONS_DIR = ROOT / "editions"


def load_editions():
    editions = []
    for path in sorted(EDITIONS_DIR.glob("*.json")):
        with path.open(encoding="utf-8") as handle:
            edition = json.load(handle)
        check_edition(path, edition)
        editions.append(edition)
    editions.sort(key=lambda e: e["date"], reverse=True)
    return editions


def check_edition(path, edition):
    problems = []
    if edition.get("date") != path.stem:
        problems.append("the date inside the file does not match the file name")
    try:
        published = datetime.fromisoformat(edition["published"])
        if published.tzinfo is None:
            problems.append("'published' needs a time zone, for example +01:00")
    except (KeyError, ValueError):
        problems.append("'published' is missing or not an ISO date and time")
    stories = edition.get("stories", [])
    if not 1 <= len(stories) <= MAX_STORIES:
        problems.append(f"it has {len(stories)} stories, it must have between 1 and {MAX_STORIES}")
    seen_titles = set()
    for number, story in enumerate(stories, start=1):
        for field in REQUIRED_FIELDS:
            if not str(story.get(field, "")).strip():
                problems.append(f"story {number} is missing '{field}'")
        if not str(story.get("url", "")).startswith("https://"):
            problems.append(f"story {number} needs an https link")
        title = story.get("title", "").strip().lower()
        if title in seen_titles:
            problems.append(f"story {number} repeats another title")
        seen_titles.add(title)
    if problems:
        sys.exit(f"{path.name} has problems:\n- " + "\n- ".join(problems))


def story_html(story):
    return (
        f"<p>{escape(story['summary'])}</p>"
        f"<p><strong>Why it matters.</strong> {escape(story['why'])}</p>"
        f"<p>Source: <a href=\"{escape(story['url'])}\">{escape(story['source'])}</a></p>"
    )


def build_feed(editions):
    newest = datetime.fromisoformat(editions[0]["published"])
    items = []
    for edition in editions[:EDITIONS_IN_FEED]:
        published = datetime.fromisoformat(edition["published"])
        for number, story in enumerate(edition["stories"], start=1):
            # Story 1 gets the latest time so readers list the stories in order.
            when = published - timedelta(minutes=number - 1)
            guid = f"daily-ten-{edition['date']}-{number:02d}"
            items.append(
                "    <item>\n"
                f"      <title>{escape(story['title'])}</title>\n"
                f"      <link>{escape(story['url'])}</link>\n"
                f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
                f"      <pubDate>{format_datetime(when)}</pubDate>\n"
                f"      <category>{escape(story.get('topic', 'World'))}</category>\n"
                f"      <description>{escape(story_html(story))}</description>\n"
                "    </item>"
            )
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
        "<rss version=\"2.0\" xmlns:atom=\"http://www.w3.org/2005/Atom\">\n"
        "  <channel>\n"
        f"    <title>{FEED_TITLE}</title>\n"
        f"    <link>{SITE_URL}</link>\n"
        f"    <description>{escape(FEED_DESCRIPTION)}</description>\n"
        "    <language>en</language>\n"
        f"    <lastBuildDate>{format_datetime(newest)}</lastBuildDate>\n"
        f"    <atom:link href=\"{FEED_URL}\" rel=\"self\" type=\"application/rss+xml\"/>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def build_page(editions):
    latest = editions[0]
    day = datetime.fromisoformat(latest["date"]).strftime("%A %-d %B %Y")
    stories = "\n".join(
        "    <li>\n"
        f"      <h2><a href=\"{escape(s['url'])}\">{escape(s['title'])}</a></h2>\n"
        f"      <p>{escape(s['summary'])}</p>\n"
        f"      <p class=\"why\"><strong>Why it matters.</strong> {escape(s['why'])}</p>\n"
        f"      <p class=\"source\">{escape(s.get('topic', 'World'))} · {escape(s['source'])}</p>\n"
        "    </li>"
        for s in latest["stories"]
    )
    earlier = "\n".join(
        f"    <li>{escape(e['date'])}: {escape(e['stories'][0]['title'])} and {len(e['stories']) - 1} more</li>"
        for e in editions[1:EDITIONS_IN_FEED]
    )
    earlier_block = f"  <h3>Earlier this week</h3>\n  <ul class=\"earlier\">\n{earlier}\n  </ul>\n" if earlier else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{FEED_TITLE}: {escape(day)}</title>
  <link rel="alternate" type="application/rss+xml" title="{FEED_TITLE}" href="{FEED_URL}">
  <style>
    body {{ font: 17px/1.55 -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif; max-width: 42rem; margin: 2.5rem auto; padding: 0 1.25rem; color: #1a1a1a; background: #fbfaf7; }}
    header p {{ color: #666; margin-top: 0; }}
    ol {{ padding-left: 1.4rem; }}
    li {{ margin-bottom: 1.8rem; }}
    h1 {{ margin-bottom: 0.2rem; }}
    h2 {{ font-size: 1.15rem; margin: 0 0 0.3rem; }}
    h2 a {{ color: inherit; }}
    .why {{ color: #333; }}
    .source {{ color: #777; font-size: 0.85rem; }}
    .earlier li {{ margin-bottom: 0.4rem; }}
    @media (prefers-color-scheme: dark) {{ body {{ background: #141414; color: #eee; }} .why {{ color: #ccc; }} header p, .source {{ color: #999; }} }}
  </style>
</head>
<body>
  <header>
    <h1>{FEED_TITLE}</h1>
    <p>{escape(day)} · the stories that matter most, nothing else · <a href="{FEED_URL}">RSS feed</a></p>
  </header>
  <ol>
{stories}
  </ol>
{earlier_block}</body>
</html>
"""


def main():
    editions = load_editions()
    if not editions:
        sys.exit("No editions found in editions/.")
    (ROOT / "feed.xml").write_text(build_feed(editions), encoding="utf-8")
    (ROOT / "index.html").write_text(build_page(editions), encoding="utf-8")
    print(f"Built feed.xml and index.html from {min(len(editions), EDITIONS_IN_FEED)} edition(s), latest {editions[0]['date']}.")


if __name__ == "__main__":
    main()
