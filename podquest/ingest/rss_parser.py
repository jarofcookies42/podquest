"""Parse podcast RSS feeds and extract episode metadata."""
import feedparser
import json
from pathlib import Path
from datetime import datetime
from typing import Optional
from podquest.utils.config import DATA_DIR


def parse_feed(rss_url: str, max_episodes: Optional[int] = None) -> list[dict]:
    """Parse a podcast RSS feed and return episode metadata."""
    print(f"Fetching RSS feed: {rss_url}")
    feed = feedparser.parse(rss_url)
    if feed.bozo and not feed.entries:
        raise ValueError(f"Failed to parse RSS feed: {feed.bozo_exception}")
    podcast_name = feed.feed.get("title", "Unknown Podcast")
    print(f"Found podcast: {podcast_name} ({len(feed.entries)} episodes)")
    episodes = []
    for entry in feed.entries:
        audio_url = None
        for link in entry.get("links", []):
            if link.get("type", "").startswith("audio/") or \
               link.get("href", "").endswith((".mp3", ".m4a", ".wav")):
                audio_url = link["href"]
                break
        if not audio_url:
            for enc in entry.get("enclosures", []):
                if enc.get("type", "").startswith("audio/"):
                    audio_url = enc["href"]
                    break
        if not audio_url:
            continue
        published = None
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            published = datetime(*entry.published_parsed[:6]).isoformat()
        episode = {
            "title": entry.get("title", "Untitled"),
            "audio_url": audio_url,
            "published": published,
            "duration": entry.get("itunes_duration", None),
            "description": entry.get("summary", ""),
            "episode_id": entry.get("id", audio_url),
            "podcast_name": podcast_name,
        }
        episodes.append(episode)
    episodes.sort(key=lambda e: e["published"] or "", reverse=True)
    if max_episodes:
        episodes = episodes[:max_episodes]
    print(f"Parsed {len(episodes)} episodes with audio")
    return episodes


def save_episode_index(episodes: list[dict], podcast_slug: str) -> Path:
    index_path = DATA_DIR / f"{podcast_slug}_episodes.json"
    with open(index_path, "w") as f:
        json.dump(episodes, f, indent=2)
    print(f"Episode index saved to {index_path}")
    return index_path


def load_episode_index(podcast_slug: str) -> list[dict]:
    index_path = DATA_DIR / f"{podcast_slug}_episodes.json"
    if not index_path.exists():
        raise FileNotFoundError(f"No episode index found at {index_path}")
    with open(index_path) as f:
        return json.load(f)
