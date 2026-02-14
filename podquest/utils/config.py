"""Configuration management for podQuest."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
AUDIO_DIR = DATA_DIR / "audio"
TRANSCRIPT_DIR = DATA_DIR / "transcripts"
CHROMA_DIR = DATA_DIR / "chroma"

for d in [AUDIO_DIR, TRANSCRIPT_DIR, CHROMA_DIR]:
    d.mkdir(parents=True, exist_ok=True)

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
WHISPER_MODEL = os.getenv("WHISPER_MODEL", "large-v3")
WHISPER_DEVICE = os.getenv("WHISPER_DEVICE", "cpu")
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

PODCASTS = {
    "sysk": {
        "name": "Stuff You Should Know",
        "rss_url": "https://feeds.megaphone.fm/stuffyoushouldknow",
        "hosts": ["Josh Clark", "Chuck Bryant"],
    }
}
