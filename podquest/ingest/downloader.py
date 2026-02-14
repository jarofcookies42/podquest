"""Download podcast audio files from parsed feed data."""
import requests
from pathlib import Path
from tqdm import tqdm
from typing import Optional
from podquest.utils.config import AUDIO_DIR


def download_episode(episode: dict, podcast_slug: str, output_dir: Optional[Path] = None) -> Path:
    out_dir = output_dir or AUDIO_DIR / podcast_slug
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_title = "".join(c if c.isalnum() or c in " -_" else "" for c in episode["title"])[:80].strip()
    date_prefix = episode["published"][:10] if episode["published"] else "unknown"
    filename = f"{date_prefix}_{safe_title}.mp3"
    filepath = out_dir / filename
    if filepath.exists():
        print(f"Already downloaded: {filename}")
        return filepath
    print(f"Downloading: {episode['title']}")
    response = requests.get(episode["audio_url"], stream=True)
    response.raise_for_status()
    total_size = int(response.headers.get("content-length", 0))
    with open(filepath, "wb") as f:
        with tqdm(total=total_size, unit="B", unit_scale=True, desc=filename[:40]) as pbar:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
                pbar.update(len(chunk))
    return filepath


def download_batch(episodes: list[dict], podcast_slug: str, max_episodes: Optional[int] = None) -> list[Path]:
    to_download = episodes[:max_episodes] if max_episodes else episodes
    paths = []
    for i, ep in enumerate(to_download, 1):
        print(f"[{i}/{len(to_download)}] ", end="")
        try:
            paths.append(download_episode(ep, podcast_slug))
        except Exception as e:
            print(f"Failed: {ep['title']}: {e}")
    print(f"Downloaded {len(paths)}/{len(to_download)} episodes")
    return paths
