#!/usr/bin/env python3
"""
Zero-token automatic Antigravity conversation -> Obsidian Second Brain sync.

Scans Antigravity transcript.jsonl files incrementally and writes clean,
compact Markdown session notes into ObsidianVault/05-Daily-Logs/chats/ plus
a non-destructive daily index in ObsidianVault/05-Daily-Logs/YYYY-MM-DD.md.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

USER_PROFILE = Path(os.environ.get("USERPROFILE", Path.home()))
GEMINI_DIR = USER_PROFILE / ".gemini" / "antigravity"
BRAIN_DIR = GEMINI_DIR / "brain"
CLAUDE_DIR = USER_PROFILE / ".claude"
CLAUDE_PROJECTS_DIR = CLAUDE_DIR / "projects"
CLAUDE_SESSIONS_DIR = CLAUDE_DIR / "sessions"
VAULT_PATH = Path(os.environ.get("OBSIDIAN_VAULT_PATH", str(USER_PROFILE / "ObsidianVault")))
DAILY_DIR = VAULT_PATH / "05-Daily-Logs"
CHATS_DIR = DAILY_DIR / "chats"
CACHE_DIR = GEMINI_DIR / "cache"
LOGS_DIR = GEMINI_DIR / "logs"
STATE_FILE = CACHE_DIR / "obsidian_autosync_state.json"
LOG_FILE = LOGS_DIR / "obsidian_autosync.log"

TASK_NAME = "AntigravityObsidianAutoSync"
AUTO_SECTION_HEADER = "## 💬 Auto-Synced Chat Sessions"
MAX_ASSISTANT_CHARS = 2200
MAX_USER_CHARS = 1200

USER_REQ_RE = re.compile(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", re.DOTALL)
MENTION_RE = re.compile(r"@\[([^\]]+)\]\([^)]+\)")
WIKILINK_RE = re.compile(r"(?<!`)\[\[([^\]]+)\]\](?!`)")
SLUG_BAD_RE = re.compile(r"[^a-zA-Z0-9\s_-]+")
SECRET_PATTERNS = [
    (re.compile(r"https://discord(?:app)?\.com/api/webhooks/[0-9]+/[A-Za-z0-9_\-]+"), "[REDACTED_DISCORD_WEBHOOK]"),
    (re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"), "[REDACTED_GITHUB_TOKEN]"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "[REDACTED_GITHUB_PAT]"),
    (re.compile(r"\bAIza[0-9A-Za-z\-_]{20,}\b"), "[REDACTED_GOOGLE_API_KEY]"),
    (re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9\-_]{20,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(r"\bpplx-[A-Za-z0-9]{20,}\b"), "[REDACTED_PERPLEXITY_KEY]"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b"), "[REDACTED_SLACK_TOKEN]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[REDACTED_AWS_KEY]"),
]


def redact_secrets(text: str) -> str:
    """Redact common API keys, tokens, and webhooks before persisting chat notes."""
    for pat, repl in SECRET_PATTERNS:
        text = pat.sub(repl, text)
    return text


def log_msg(msg: str) -> None:
    """Append a timestamped line to the autosync log with simple rotation."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    try:
        if LOG_FILE.exists() and LOG_FILE.stat().st_size > 2 * 1024 * 1024:
            LOG_FILE.write_text(f"[{ts}] Log rotated.\n", encoding="utf-8")
        with LOG_FILE.open("a", encoding="utf-8") as fh:
            fh.write(f"[{ts}] {msg}\n")
    except Exception:
        pass


def load_state() -> dict:
    """Load incremental sync state from disk."""
    if not STATE_FILE.exists():
        return {"conversations": {}}
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("conversations"), dict):
            return data
    except Exception:
        pass
    return {"conversations": {}}


def save_state(state: dict) -> None:
    """Persist incremental sync state atomically."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(STATE_FILE)


def parse_local_dt(iso_str: str | None) -> datetime:
    """Convert an ISO-8601 UTC timestamp to the local timezone."""
    if not iso_str:
        return datetime.now().astimezone()
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.astimezone()
    except Exception:
        return datetime.now().astimezone()


def extract_user_text(raw: str) -> str:
    """Extract clean user prompt text from Antigravity USER_INPUT wrapper."""
    if not raw:
        return ""
    match = USER_REQ_RE.search(raw)
    text = match.group(1) if match else raw
    text = re.sub(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", "", text, flags=re.DOTALL)
    text = re.sub(r"<USER_SETTINGS_CHANGE>.*?</USER_SETTINGS_CHANGE>", "", text, flags=re.DOTALL)
    text = MENTION_RE.sub(r"`\1`", text)
    return text.strip()


def escape_stray_wikilinks(text: str) -> str:
    """Wrap raw wikilinks in backticks so audit-graph never flags chat examples as broken."""
    return WIKILINK_RE.sub(r"`[[\1]]`", text)


def clip_text(text: str, limit: int) -> str:
    """Trim overly long blocks cleanly while preserving readability."""
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "\n\n*(…dipersingkas agar hemat ruang)*"


def make_title_and_slug(first_user_text: str, cid: str) -> tuple[str, str]:
    """Derive a human-readable title and safe filename slug from the first prompt."""
    first_line = ""
    for line in first_user_text.splitlines():
        cleaned = re.sub(r"https?://\S+", "", line).strip(" `*-#>")
        if cleaned:
            first_line = cleaned
            break
    if not first_line:
        first_line = f"Chat {cid[:8]}"

    title = first_line[:68].strip()
    if len(first_line) > 68:
        title = title.rsplit(" ", 1)[0].strip() + "…"

    slug_base = SLUG_BAD_RE.sub("", first_line.lower())
    slug_words = [w for w in re.split(r"[\s_]+", slug_base) if w][:6]
    slug = "-".join(slug_words) if slug_words else "session"
    return title, slug[:45]


def parse_transcript(transcript_path: Path, cid: str) -> dict | None:
    """Parse explicit user turns and assistant responses from transcript.jsonl."""
    turns: list[dict] = []
    first_dt: datetime | None = None
    last_dt: datetime | None = None

    with transcript_path.open("r", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                step = json.loads(line)
            except json.JSONDecodeError:
                continue

            stype = step.get("type")
            source = step.get("source")
            dt = parse_local_dt(step.get("created_at"))

            if stype == "USER_INPUT" and source == "USER_EXPLICIT":
                user_text = extract_user_text(step.get("content") or "")
                if not user_text:
                    continue
                if first_dt is None:
                    first_dt = dt
                last_dt = dt
                turns.append({"role": "User", "time": dt.strftime("%H:%M"), "text": user_text})
            elif stype == "PLANNER_RESPONSE" and source == "MODEL":
                content = (step.get("content") or "").strip()
                if not content:
                    continue
                if first_dt is None:
                    first_dt = dt
                last_dt = dt
                turns.append({"role": "Assistant", "time": dt.strftime("%H:%M"), "text": content})

    user_turns = [t for t in turns if t["role"] == "User"]
    if not user_turns or first_dt is None or last_dt is None:
        return None

    title, slug = make_title_and_slug(user_turns[0]["text"], cid)
    return {
        "cid": cid,
        "source_app": "antigravity",
        "title": title,
        "slug": slug,
        "first_dt": first_dt,
        "last_dt": last_dt,
        "turns": turns,
        "user_turn_count": len(user_turns),
        "first_snippet": " ".join(user_turns[0]["text"].split())[:110],
    }


def load_claude_session_names() -> dict[str, str]:
    """Load optional human-friendly session names from ~/.claude/sessions/*.json."""
    names: dict[str, str] = {}
    if not CLAUDE_SESSIONS_DIR.exists():
        return names
    for meta_file in CLAUDE_SESSIONS_DIR.glob("*.json"):
        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8", errors="ignore"))
            sid = meta.get("sessionId")
            name = (meta.get("name") or "").strip()
            if sid and name:
                names[sid] = name
        except Exception:
            continue
    return names


def extract_claude_blocks(content: object) -> str:
    """Extract only plain text blocks from Claude Code message content."""
    if isinstance(content, str):
        text = content
    elif isinstance(content, list):
        parts = [
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        ]
        text = "\n".join(p for p in parts if p)
    else:
        return ""

    text = re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.DOTALL)
    text = re.sub(r"<local-command-caveat>.*?</local-command-caveat>", "", text, flags=re.DOTALL)
    return text.strip()


def parse_claude_transcript(jsonl_path: Path, session_id: str, session_names: dict[str, str]) -> dict | None:
    """Parse explicit user prompts and assistant text replies from a Claude Code JSONL file."""
    turns: list[dict] = []
    first_dt: datetime | None = None
    last_dt: datetime | None = None

    with jsonl_path.open("r", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                step = json.loads(line)
            except json.JSONDecodeError:
                continue

            if step.get("isMeta") or step.get("isSidechain"):
                continue

            stype = step.get("type")
            if stype not in ("user", "assistant"):
                continue

            msg = step.get("message") or {}
            text = extract_claude_blocks(msg.get("content"))
            if not text:
                continue

            dt = parse_local_dt(step.get("timestamp"))
            if first_dt is None:
                first_dt = dt
            last_dt = dt
            role = "User" if stype == "user" else "Assistant"
            turns.append({"role": role, "time": dt.strftime("%H:%M"), "text": text})

    user_turns = [t for t in turns if t["role"] == "User"]
    if not user_turns or first_dt is None or last_dt is None:
        return None

    named_title = session_names.get(session_id)
    fallback_title, slug = make_title_and_slug(user_turns[0]["text"], session_id)
    title = named_title or fallback_title
    if named_title:
        _, slug = make_title_and_slug(named_title, session_id)
    return {
        "cid": session_id,
        "source_app": "claude-code",
        "title": title,
        "slug": slug,
        "first_dt": first_dt,
        "last_dt": last_dt,
        "turns": turns,
        "user_turn_count": len(user_turns),
        "first_snippet": " ".join(user_turns[0]["text"].split())[:110],
    }


def render_chat_note(parsed: dict) -> str:
    """Render a conversation note with valid YAML frontmatter and wikilinks."""
    date_str = parsed["first_dt"].strftime("%Y-%m-%d")
    updated_str = parsed["last_dt"].strftime("%Y-%m-%d %H:%M:%S")
    safe_title = parsed["title"].replace('"', "'")
    source_app = parsed.get("source_app", "antigravity")

    lines = [
        "---",
        f'title: "{safe_title}"',
        f"date: {date_str}",
        f'updated: "{updated_str}"',
        f'conversation_id: "{parsed["cid"]}"',
        f"source: {source_app}",
        "category: 05-Daily-Logs",
        f"tags: [chat-history, {source_app}, auto-sync]",
        "status: active",
        "---",
        "",
        f'# {parsed["title"]}',
        "",
        f'- **Tanggal**: [[05-Daily-Logs/{date_str}|{date_str}]] | **Indeks**: [[00-Index/Home|Home]]',
        f'- **Sumber**: `{source_app}` | **Session ID**: `{parsed["cid"]}`',
        f'- **Total Giliran User**: {parsed["user_turn_count"]}',
        "",
        "---",
        "",
    ]

    for turn in parsed["turns"]:
        limit = MAX_USER_CHARS if turn["role"] == "User" else MAX_ASSISTANT_CHARS
        body = redact_secrets(escape_stray_wikilinks(clip_text(turn["text"], limit)))
        icon = "🧑" if turn["role"] == "User" else "🤖"
        lines.append(f'### {icon} {turn["role"]} ({turn["time"]})')
        lines.append("")
        lines.append(body)
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def update_daily_index(date_str: str, parsed: dict, chat_rel_no_ext: str) -> None:
    """Insert or update a single session bullet in 05-Daily-Logs/YYYY-MM-DD.md."""
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    daily_file = DAILY_DIR / f"{date_str}.md"

    if not daily_file.exists():
        header = (
            "---\n"
            f'title: "Daily AI Log - {date_str}"\n'
            f"date: {date_str}\n"
            "tags: [daily-log, ai-activity]\n"
            "status: completed\n"
            "---\n\n"
            f"# 📅 Daily AI Activity Log — {date_str}\n\n"
            "Chronological worklog of activities, task milestones, and system learnings recorded on this date.\n\n"
            "---\n"
        )
        daily_file.write_text(header, encoding="utf-8")

    content = daily_file.read_text(encoding="utf-8", errors="ignore")
    short_id = parsed["cid"][:8]
    start_time = parsed["first_dt"].strftime("%H:%M")
    safe_snippet = redact_secrets(escape_stray_wikilinks(parsed["first_snippet"])).replace("|", "/")
    safe_title = parsed["title"].replace("|", "/").replace("[", "(").replace("]", ")")
    source_tag = "[Claude Code] " if parsed.get("source_app") == "claude-code" else ""
    entry_line = (
        f"- **{start_time}** · {source_tag}[[{chat_rel_no_ext}|{safe_title}]] "
        f"*({parsed['user_turn_count']} prompt, `{short_id}`)* — {safe_snippet}"
    )

    if AUTO_SECTION_HEADER not in content:
        updated = content.rstrip() + f"\n\n{AUTO_SECTION_HEADER}\n{entry_line}\n"
        daily_file.write_text(updated, encoding="utf-8")
        return

    before, after = content.split(AUTO_SECTION_HEADER, 1)
    section_lines = after.splitlines()
    marker = f"`{short_id}`"
    replaced = False
    new_section_lines: list[str] = []

    for line in section_lines:
        if marker in line:
            new_section_lines.append(entry_line)
            replaced = True
        else:
            new_section_lines.append(line)

    if not replaced:
        insert_idx = 0
        while insert_idx < len(new_section_lines) and new_section_lines[insert_idx].strip() == "":
            insert_idx += 1
        new_section_lines.insert(insert_idx, entry_line)

    rebuilt = before + AUTO_SECTION_HEADER + "\n" + "\n".join(new_section_lines).strip() + "\n"
    daily_file.write_text(rebuilt, encoding="utf-8")


def sync_all(force: bool = False) -> dict:
    """Incrementally sync Antigravity and Claude Code transcripts to ObsidianVault."""
    CHATS_DIR.mkdir(parents=True, exist_ok=True)
    state = load_state()
    conv_state = state["conversations"]

    scanned = 0
    synced = 0
    ignored = 0
    skipped = 0

    sources: list[tuple[str, str, Path]] = []
    if BRAIN_DIR.exists():
        for transcript in sorted(BRAIN_DIR.glob("*/.system_generated/logs/transcript.jsonl")):
            cid = transcript.parents[2].name
            sources.append(("antigravity", cid, transcript))

    claude_names = load_claude_session_names()
    if CLAUDE_PROJECTS_DIR.exists():
        for jsonl in sorted(CLAUDE_PROJECTS_DIR.glob("*/*.jsonl")):
            sid = jsonl.stem
            sources.append(("claude-code", f"claude:{sid}", jsonl))

    for source_app, state_key, file_path in sources:
        scanned += 1
        try:
            st = file_path.stat()
        except OSError:
            continue

        prev = conv_state.get(state_key, {})
        if (
            not force
            and prev.get("mtime_ns") == st.st_mtime_ns
            and prev.get("size") == st.st_size
        ):
            if prev.get("ignored"):
                ignored += 1
            else:
                skipped += 1
            continue

        if source_app == "antigravity":
            parsed = parse_transcript(file_path, state_key)
        else:
            raw_sid = state_key.split(":", 1)[1]
            parsed = parse_claude_transcript(file_path, raw_sid, claude_names)

        if parsed is None:
            conv_state[state_key] = {
                "mtime_ns": st.st_mtime_ns,
                "size": st.st_size,
                "ignored": True,
            }
            ignored += 1
            continue

        date_str = parsed["first_dt"].strftime("%Y-%m-%d")
        rel_path = prev.get("note_rel_path")
        if rel_path and (VAULT_PATH / rel_path).exists():
            note_path = VAULT_PATH / rel_path
        else:
            prefix = "cc_" if source_app == "claude-code" else ""
            filename = f"{date_str}_{prefix}{parsed['cid'][:8]}_{parsed['slug']}.md"
            rel_path = f"05-Daily-Logs/chats/{filename}"
            note_path = VAULT_PATH / rel_path

        note_path.parent.mkdir(parents=True, exist_ok=True)
        note_path.write_text(render_chat_note(parsed), encoding="utf-8")

        rel_no_ext = rel_path[:-3].replace("\\", "/")
        update_daily_index(date_str, parsed, rel_no_ext)

        conv_state[state_key] = {
            "mtime_ns": st.st_mtime_ns,
            "size": st.st_size,
            "ignored": False,
            "source": source_app,
            "note_rel_path": rel_path.replace("\\", "/"),
            "date": date_str,
            "turns": parsed["user_turn_count"],
        }
        synced += 1

    state["last_run"] = datetime.now().astimezone().isoformat(timespec="seconds")
    save_state(state)
    summary = {"scanned": scanned, "synced": synced, "ignored": ignored, "skipped": skipped}
    if synced > 0:
        log_msg(f"Auto-sync complete: {summary}")
    return summary


def install_windows_task(interval_minutes: int = 5) -> int:
    """Register a silent Windows Task Scheduler job using pythonw.exe."""
    if sys.platform != "win32":
        print("Task registration is Windows-only.")
        return 1

    script_path = Path(__file__).resolve()
    candidate_pythonw = Path(sys.executable).with_name("pythonw.exe")
    pythonw = str(candidate_pythonw if candidate_pythonw.exists() else (shutil.which("pythonw") or sys.executable))
    cmd_tr = f'"{pythonw}" "{script_path}" sync'

    res = subprocess.run(
        [
            "schtasks",
            "/create",
            "/tn",
            TASK_NAME,
            "/tr",
            cmd_tr,
            "/sc",
            "minute",
            "/mo",
            str(interval_minutes),
            "/f",
        ],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(f"[ERROR] Failed to register task: {res.stderr or res.stdout}", file=sys.stderr)
        return res.returncode

    print(f"[SUCCESS] Registered Windows Scheduled Task '{TASK_NAME}' (every {interval_minutes} min, silent pythonw).")
    return 0


def print_status() -> None:
    """Show autosync state and Windows Task Scheduler status."""
    state = load_state()
    convs = state.get("conversations", {})
    tracked = sum(1 for v in convs.values() if not v.get("ignored"))
    ignored = sum(1 for v in convs.values() if v.get("ignored"))
    print(f"Vault       : {VAULT_PATH}")
    print(f"Last Run    : {state.get('last_run', 'never')}")
    print(f"Tracked Chat: {tracked} (ignored internal/subagents: {ignored})")

    if sys.platform == "win32":
        res = subprocess.run(
            ["schtasks", "/query", "/tn", TASK_NAME, "/fo", "LIST"],
            capture_output=True,
            text=True,
        )
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if any(k in line for k in ("TaskName:", "Status:", "Next Run Time:", "Last Run Time:")):
                    print(line)
        else:
            print(f"Scheduled Task '{TASK_NAME}': NOT INSTALLED")


def graphify_check_today() -> dict:
    """Sync transcripts, then check which active/today vault files need graphify --update."""
    sync_summary = sync_all()
    today_str = datetime.now().astimezone().strftime("%Y-%m-%d")
    manifest_file = VAULT_PATH / "graphify-out" / "manifest.json"
    if not manifest_file.exists():
        return {
            "today": today_str,
            "sync": sync_summary,
            "manifest_exists": False,
            "needs_update": True,
            "active_today_files": [],
            "other_changed_files": [],
            "deleted_files": [],
        }

    orig_cwd = os.getcwd()
    try:
        os.chdir(VAULT_PATH)
        from graphify.detect import detect_incremental
        from graphify.paths import out_path
        from graphify.watch import _read_build_excludes, _read_build_gitignore

        res = detect_incremental(
            VAULT_PATH,
            extra_excludes=_read_build_excludes(out_path()),
            gitignore=_read_build_gitignore(out_path()),
        )
    finally:
        os.chdir(orig_cwd)

    all_changed = [f for files in (res.get("new_files") or {}).values() for f in files]
    active_today = []
    other_changed = []
    for fpath in all_changed:
        p = Path(fpath)
        try:
            mtime_date = datetime.fromtimestamp(p.stat().st_mtime).astimezone().strftime("%Y-%m-%d")
        except OSError:
            mtime_date = ""
        if today_str in p.name or mtime_date == today_str:
            active_today.append(fpath)
        else:
            other_changed.append(fpath)

    deleted = list(res.get("deleted_files") or [])
    return {
        "today": today_str,
        "sync": sync_summary,
        "manifest_exists": True,
        "needs_update": bool(active_today or other_changed or deleted),
        "active_today_files": active_today,
        "other_changed_files": other_changed,
        "deleted_files": deleted,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-token Antigravity -> Obsidian Auto-Sync")
    sub = parser.add_subparsers(dest="cmd")

    sync_p = sub.add_parser("sync", help="Run incremental sync once")
    sync_p.add_argument("--force", action="store_true", help="Re-sync all transcripts")

    inst_p = sub.add_parser("install-task", help="Register Windows Task Scheduler job")
    inst_p.add_argument("--minutes", type=int, default=5, help="Sync interval in minutes (default: 5)")

    sub.add_parser("status", help="Show sync state and scheduled task status")
    sub.add_parser("graphify-check", help="Check active/today Obsidian files needing graphify --update")

    args = parser.parse_args()
    cmd = args.cmd or "sync"

    if cmd == "sync":
        res = sync_all(force=getattr(args, "force", False))
        print(json.dumps(res, ensure_ascii=False))
    elif cmd == "install-task":
        sys.exit(install_windows_task(args.minutes))
    elif cmd == "status":
        print_status()
    elif cmd == "graphify-check":
        print(json.dumps(graphify_check_today(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
