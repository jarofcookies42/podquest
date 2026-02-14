# 🎙️ podQuest

**Talk to any podcast like it's a superfan who remembers everything.**

podQuest ingests entire podcast archives — transcribes, indexes, and understands them — then lets you have a conversation with the content. Not keyword search. Not transcript ctrl+F. A real conversation with 1,800+ episodes.

> "What were the funniest off-topic tangents this year?"  
> "Did they ever disagree about something scientific?"  
> "When did cheese come up? Not a cheese episode — just any time cheese was mentioned."

## How it works

```
Podcast RSS Feed → Audio Download → Whisper Transcription + Speaker Diarization
    → Chunking & Embedding → Vector Database → Conversational RAG Interface
```

1. **Ingest** — Point podQuest at any podcast RSS feed
2. **Transcribe** — Whisper large-v3 with pyannote speaker diarization
3. **Index** — Transcripts chunked, embedded, stored in vector DB with metadata
4. **Talk** — Ask anything. RAG retrieves relevant chunks, LLM gives real answers with citations

## Tech Stack

- **Transcription**: OpenAI Whisper large-v3
- **Speaker Diarization**: pyannote.audio
- **Embeddings**: sentence-transformers
- **Vector Store**: ChromaDB (local) → Pinecone (production)
- **LLM Layer**: Claude API / Gemini API
- **Backend**: Python / FastAPI

## Status

🚧 MVP in development — First target: Stuff You Should Know (1,800+ episodes)

MIT License | Built by [Jack](https://github.com/jarofcookies42)
