#!/usr/bin/env python3
"""
Obsidian Semantic Vector Search for Antigravity AI Agent
Uses local Ollama nomic-embed-text embeddings to perform semantic vector similarity search
over all notes in ~/ObsidianVault with local disk caching.
Zero cloud cost, 100% private.
"""

import os
import sys
import json
import math
import hashlib
import urllib.request
import argparse
from pathlib import Path

# UTF-8 stdout configuration for Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

USER_HOME = Path(os.environ.get("USERPROFILE", Path.home()))
VAULT_PATH = Path(os.environ.get("OBSIDIAN_VAULT_PATH", USER_HOME / "ObsidianVault"))
CACHE_DIR = USER_HOME / ".gemini" / "antigravity" / "cache"
CACHE_FILE = CACHE_DIR / "obsidian_embeddings_cache.json"

OLLAMA_EMBED_URL = "http://127.0.0.1:11434/api/embed"
MODEL_NAME = "nomic-embed-text"

CACHE_DIR.mkdir(parents=True, exist_ok=True)

def get_embedding(text: str):
    payload = json.dumps({"model": MODEL_NAME, "input": text}).encode("utf-8")
    req = urllib.request.Request(
        OLLAMA_EMBED_URL,
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        embs = data.get("embeddings", [])
        return embs[0] if embs else []

def cosine_similarity(v1, v2):
    if not v1 or not v2 or len(v1) != len(v2):
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    mag1 = math.sqrt(sum(a * a for a in v1))
    mag2 = math.sqrt(sum(b * b for b in v2))
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot / (mag1 * mag2)

def load_cache():
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}

def save_cache(cache):
    try:
        CACHE_FILE.write_text(json.dumps(cache), encoding="utf-8")
    except Exception:
        pass

def search_vault(query: str, top_k: int = 5):
    try:
        query_vec = get_embedding(query)
    except Exception as e:
        print(f"Error querying Ollama embedding: {e}. Is Ollama running?", file=sys.stderr)
        sys.exit(1)

    cache = load_cache()
    scores = []
    updated = False

    for md_file in VAULT_PATH.rglob("*.md"):
        if ".obsidian" in md_file.parts or ".trash" in md_file.parts:
            continue
        try:
            content = md_file.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        file_hash = hashlib.md5(content.encode("utf-8")).hexdigest()
        rel_path = str(md_file.relative_to(VAULT_PATH))

        cached = cache.get(rel_path)
        if cached and cached.get("hash") == file_hash:
            doc_vec = cached.get("embedding")
        else:
            # Embed first 1500 chars of note
            summary = content[:1500]
            try:
                doc_vec = get_embedding(summary)
                cache[rel_path] = {"hash": file_hash, "embedding": doc_vec}
                updated = True
            except Exception:
                continue

        sim = cosine_similarity(query_vec, doc_vec)
        scores.append((sim, rel_path, content))

    if updated:
        save_cache(cache)

    scores.sort(key=lambda x: x[0], reverse=True)
    return scores[:top_k]

def main():
    parser = argparse.ArgumentParser(description="Obsidian Semantic Vector Search")
    parser.add_argument("query", help="Semantic query string")
    parser.add_argument("--top", type=int, default=5, help="Number of results (default: 5)")
    args = parser.parse_args()

    results = search_vault(args.query, args.top)
    print(f"\n🔍 [SEMANTIC SEARCH] Query: \"{args.query}\"")
    print("=" * 65)

    for rank, (score, rel_path, content) in enumerate(results, 1):
        # Snippet extraction
        lines = [l for l in content.splitlines() if l.strip() and not l.startswith("---")][:4]
        snippet = " ".join(lines)[:180] + "..." if lines else ""
        pct = f"{score * 100:.1f}%"
        print(f"\n{rank}. 📄 [[{rel_path}]] (Match: {pct})")
        print(f"   Excerpt: {snippet}")
    print("=" * 65 + "\n")

if __name__ == "__main__":
    main()
