#!/usr/bin/env python3
"""
Obsidian Second Brain Bridge for Antigravity AI Agent
Provides automated vault management, note creation, semantic search,
surgical appending, daily activity logging, and knowledge graph auditing.
"""

import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime

# UTF-8 stdout configuration for Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DEFAULT_VAULT_PATH = os.environ.get("OBSIDIAN_VAULT_PATH", str(Path(os.environ.get("USERPROFILE", Path.home())) / "ObsidianVault"))
CATEGORIES = [
    "00-Index",
    "01-Projects",
    "02-Deep-Research",
    "03-Architecture",
    "04-AI-Learnings",
    "05-Daily-Logs"
]

def init_vault(vault_path=DEFAULT_VAULT_PATH):
    """Initialize PARA + LLM Wiki directory structure, settings, and Home Map of Content."""
    v_path = Path(vault_path)
    v_path.mkdir(parents=True, exist_ok=True)

    for cat in CATEGORIES:
        (v_path / cat).mkdir(parents=True, exist_ok=True)

    # Configure Obsidian app.json (enable wikilinks, attachments folder)
    obsidian_conf = v_path / ".obsidian"
    obsidian_conf.mkdir(parents=True, exist_ok=True)
    app_json = obsidian_conf / "app.json"
    if not app_json.exists():
        app_json.write_text(json.dumps({
            "useMarkdownLinks": False,
            "newFileLocation": "current",
            "attachmentFolderPath": "attachments"
        }, indent=2), encoding="utf-8")

    # Generate 00-Index/Home.md Map of Content
    home_file = v_path / "00-Index" / "Home.md"
    if not home_file.exists():
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        content = f"""---
title: Antigravity Obsidian Second Brain Dashboard
date: {now_str}
tags: [dashboard, moc, index, second-brain]
status: active
---

# 🧠 Antigravity & AI Shared Second Brain

Welcome to the Shared Knowledge Hub between User and the Antigravity AI Agent.
This system leverages a **PARA + LLM Wiki** structure to manage projects, scientific research, system architecture, and persistent learnings.

---

## 🗺️ Map of Content (Vault Navigation)

- [[01-Projects/]] — Active projects, technical specifications, feature backlogs, and PRDs.
- [[02-Deep-Research/]] — Scientific literature syntheses (arXiv, OpenAlex), STORM multi-vector findings, and citation proofs.
- [[03-Architecture/]] — System design, Architecture Decision Records (ADRs), and modular diagrams.
- [[04-AI-Learnings/]] — Root-cause bug solutions, coding preferences, and negative constraints.
- [[05-Daily-Logs/]] — Automated daily session worklogs recorded by the Antigravity Agent.

---

## ⚡ Usage Guidelines
- Use `[[Note-Name]]` for bidirectional wikilinks.
- Press **Ctrl + G** in Obsidian to open **Graph View** and visualize the AI knowledge network.
- The AI automatically appends to this knowledge base upon completing significant milestones.
"""
        home_file.write_text(content, encoding="utf-8")

    return True

def sanitize_title(title):
    """Sanitize title for filesystem naming."""
    clean = re.sub(r'[\\/*?:"<>|]', "", title)
    return clean.strip().replace(" ", "-")

def create_note(vault_path=DEFAULT_VAULT_PATH, category="01-Projects", title="Untitled", tags=None, wikilinks=None, body=""):
    """Create a standardized note with YAML frontmatter, tags, and wikilinks."""
    v_path = Path(vault_path)
    target_dir = v_path / category
    target_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{sanitize_title(title)}.md"
    file_path = target_dir / filename

    tag_list = tags if tags else []
    tag_str = ", ".join(tag_list)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    links_section = ""
    if wikilinks:
        links_section = "\n### Related Concepts\n" + "\n".join([f"- [[{link}]]" for link in wikilinks]) + "\n"

    content = f"""---
title: "{title}"
date: {now_str}
category: {category}
tags: [{tag_str}]
status: active
---

# {title}

{links_section}
{body}
"""
    file_path.write_text(content.strip() + "\n", encoding="utf-8")
    return str(file_path)

def search_vault(vault_path=DEFAULT_VAULT_PATH, query=""):
    """Search notes across the vault by title, tags, and text content with relevance ranking."""
    v_path = Path(vault_path)
    if not v_path.exists():
        return []

    terms = query.lower().split()
    results = []

    for md_file in v_path.rglob("*.md"):
        # Ignore .obsidian or hidden folders
        if any(part.startswith(".") for part in md_file.parts):
            continue

        try:
            text = md_file.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        title = md_file.stem.replace("-", " ")
        text_lower = text.lower()
        title_lower = title.lower()

        score = 0
        for t in terms:
            if t == title_lower:
                score += 20
            elif t in title_lower:
                score += 10
            if f"tags:" in text_lower and t in text_lower:
                score += 8
            if t in text_lower:
                score += text_lower.count(t)

        if score > 0:
            rel_path = md_file.relative_to(v_path)
            # Find a snippet
            snippet = ""
            for line in text.splitlines():
                if any(t in line.lower() for t in terms) and not line.startswith("---"):
                    snippet = line.strip()[:150]
                    break
            results.append({
                "title": title,
                "score": score,
                "path": str(md_file),
                "rel_path": str(rel_path),
                "snippet": snippet
            })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results

def append_to_note(note_path, section=None, content=""):
    """Surgically append content to an existing note under a section or at the end."""
    p = Path(note_path)
    if not p.exists():
        return False

    orig = p.read_text(encoding="utf-8", errors="ignore")

    if section and section in orig:
        parts = orig.split(section, 1)
        updated = parts[0] + section + "\n" + content + "\n" + parts[1]
    elif section:
        updated = orig.rstrip() + f"\n\n{section}\n{content}\n"
    else:
        updated = orig.rstrip() + f"\n\n{content}\n"

    p.write_text(updated.strip() + "\n", encoding="utf-8")
    return True

def log_session(vault_path=DEFAULT_VAULT_PATH, summary="", tags=None, author="Antigravity Lead Agent"):
    """Record an AI session log in 05-Daily-Logs/YYYY-MM-DD.md."""
    v_path = Path(vault_path)
    log_dir = v_path / "05-Daily-Logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    now_time = datetime.now().strftime("%H:%M:%S")
    log_file = log_dir / f"{today}.md"

    tag_list = ["daily-log", "ai-activity"] + (tags if tags else [])
    tag_str = ", ".join(tag_list)

    if not log_file.exists():
        header = f"""---
title: "Daily AI Log - {today}"
date: {today}
tags: [{tag_str}]
status: completed
---

# 📅 Daily AI Activity Log — {today}

Chronological worklog of activities, task milestones, and system learnings recorded on this date.

---
"""
        log_file.write_text(header, encoding="utf-8")

    entry = f"""
### ⏱️ [{now_time}] Session Entry
- **Summary**: {summary}
- **Logged by**: {author}
"""
    append_to_note(str(log_file), content=entry.strip())
    return str(log_file)

def audit_graph(vault_path=DEFAULT_VAULT_PATH):
    """Scan all wikilinks [[...]] and report knowledge graph integrity and broken links."""
    v_path = Path(vault_path)
    if not v_path.exists():
        return {"total_links": 0, "valid_links": 0, "broken_links": []}

    # 1. Index all note stems, relative paths, directories, and attachments (png, pdf, etc.)
    known_notes = set()
    for item in v_path.rglob("*"):
        if any(part.startswith(".") for part in item.parts):
            continue
        if item.is_dir():
            rel_dir = str(item.relative_to(v_path)).replace("\\", "/").lower()
            known_notes.add(rel_dir)
            known_notes.add(rel_dir + "/")
            known_notes.add(item.name.lower())
            known_notes.add(item.name.lower() + "/")
        elif item.is_file():
            rel_with_ext = str(item.relative_to(v_path)).replace("\\", "/").lower()
            known_notes.add(rel_with_ext)
            known_notes.add(item.name.lower())
            if item.suffix.lower() == ".md":
                stem = item.stem.lower()
                rel_no_ext = str(item.relative_to(v_path).with_suffix("")).replace("\\", "/").lower()
                for s in [stem, stem.replace("-", " "), stem.replace(" ", "-")]:
                    known_notes.add(s)
                for r in [rel_no_ext, rel_no_ext.replace("-", " "), rel_no_ext.replace(" ", "-")]:
                    known_notes.add(r)

    # 2. Extract and check links
    total_links = 0
    valid_links = 0
    broken_links = []

    # Match wikilinks not surrounded by backticks
    link_pattern = re.compile(r'(?<!`)\[\[([^\]\|#]+)(?:[\|#][^\]]+)?\]\](?!`)')

    for md_file in v_path.rglob("*.md"):
        if any(part.startswith(".") for part in md_file.parts):
            continue
        try:
            text = md_file.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        for match in link_pattern.finditer(text):
            target = match.group(1).strip()
            total_links += 1
            target_clean = target.replace("\\", "/").lower()
            target_stem = Path(target).stem.lower()
            rel_candidate = md_file.parent / target
            rel_md_candidate = md_file.parent / f"{target}.md"

            if (target_clean in known_notes or 
                target_stem in known_notes or 
                target_clean.replace("-", " ") in known_notes or
                target_clean.replace(" ", "-") in known_notes or
                target_stem.replace("-", " ") in known_notes or
                target_stem.replace(" ", "-") in known_notes or
                (target_clean + "/") in known_notes or
                rel_candidate.exists() or
                rel_md_candidate.exists()):
                valid_links += 1
            else:
                broken_links.append({
                    "source": str(md_file.relative_to(v_path)),
                    "target": target
                })

    return {
        "total_links": total_links,
        "valid_links": valid_links,
        "broken_links": broken_links
    }

def main():
    if len(sys.argv) < 2:
        print("Usage: obsidian-bridge <command> [args]")
        print("Commands:")
        print("  init [vault_path]              Initialize standard PARA vault & Home dashboard")
        print("  new <category> <title> [body]  Create a note with frontmatter & wikilinks")
        print("  search <query>                 Search notes by title, tag, or content")
        print("  read <relative_or_abs_path>    Read note content")
        print("  append <note_path> <content>   Append text to a note")
        print("  log [--by <author>] <summary>  Record daily AI activity log")
        print("  daily <summary>                Alias for 'log'")
        print("  status [vault_path]            Show vault path, folders, and note counts")
        print("  audit-graph [vault_path]       Check knowledge graph wikilink integrity")
        sys.exit(0)

    cmd = sys.argv[1].lower()

    if cmd == "init":
        v_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_VAULT_PATH
        init_vault(v_path)
        print(f"[SUCCESS] Vault initialized at: {v_path}")

    elif cmd == "new":
        if len(sys.argv) < 4:
            print("Usage: obsidian-bridge new <category> <title> [body]")
            sys.exit(1)
        cat = sys.argv[2]
        title = sys.argv[3]
        body = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else ""
        path = create_note(DEFAULT_VAULT_PATH, category=cat, title=title, body=body)
        print(f"[SUCCESS] Note created: {path}")

    elif cmd == "search":
        query = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        res = search_vault(DEFAULT_VAULT_PATH, query)
        print(f"\nFound {len(res)} note(s) matching '{query}':\n" + "=" * 60)
        for item in res[:10]:
            print(f"- {item['title']} (Score: {item['score']})")
            print(f"  Path: {item['rel_path']}")
            if item['snippet']:
                print(f"  Snippet: {item['snippet']}")
        print("=" * 60)

    elif cmd == "read":
        if len(sys.argv) < 3:
            print("Usage: obsidian-bridge read <note_path>")
            sys.exit(1)
        target = sys.argv[2]
        target_path = Path(target) if Path(target).is_absolute() else Path(DEFAULT_VAULT_PATH) / target
        if target_path.exists():
            print(target_path.read_text(encoding="utf-8", errors="replace"))
        else:
            print(f"[ERROR] Note not found at {target_path}")

    elif cmd == "append":
        if len(sys.argv) < 4:
            print("Usage: obsidian-bridge append <note_path> <content>")
            sys.exit(1)
        path = sys.argv[2]
        content = " ".join(sys.argv[3:])
        append_to_note(path, content=content)
        print(f"[SUCCESS] Content appended to {path}")

    elif cmd in ("log", "daily"):
        author = "Antigravity Lead Agent"
        rest = sys.argv[2:]
        summary_parts = []
        i = 0
        while i < len(rest):
            if rest[i] == "--by" and i + 1 < len(rest):
                author = rest[i + 1]
                i += 2
            elif rest[i].startswith("--by="):
                author = rest[i].split("=", 1)[1]
                i += 1
            else:
                summary_parts.append(rest[i])
                i += 1
        summary = " ".join(summary_parts) if summary_parts else "Activity recorded."
        log_path = log_session(DEFAULT_VAULT_PATH, summary=summary, author=author)
        print(f"[SUCCESS] Session logged to: {log_path}")

    elif cmd == "status":
        v_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(DEFAULT_VAULT_PATH)
        if not v_path.exists():
            print(f"[WARN] Vault not found at: {v_path}. Run 'obsidian-bridge init' first.")
            sys.exit(1)
        md_files = [p for p in v_path.rglob("*.md") if not any(part.startswith(".") for part in p.parts)]
        print(f"Obsidian Vault : {v_path}")
        print(f"Status         : READY")
        print(f"Total Notes    : {len(md_files)}")
        for cat in CATEGORIES:
            cat_dir = v_path / cat
            count = len(list(cat_dir.rglob("*.md"))) if cat_dir.exists() else 0
            print(f"  - {cat:<18}: {count} note(s)")

    elif cmd == "audit-graph":
        v_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_VAULT_PATH
        res = audit_graph(v_path)
        print(f"\nKnowledge Graph Integrity Report ({v_path}):")
        print(f"Total Wikilinks: {res['total_links']}")
        print(f"Valid Wikilinks: {res['valid_links']}")
        print(f"Broken Wikilinks: {len(res['broken_links'])}")
        for b in res['broken_links']:
            print(f"  ⚠️ In '{b['source']}': Target '[[{b['target']}]]' not found.")
        print("-" * 60)

    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)

if __name__ == "__main__":
    main()
