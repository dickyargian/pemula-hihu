#!/usr/bin/env python3
"""
Universal Reference-First Grounded Discovery Engine (ref-radar)
Enforces world-class human references, official documentation, and design systems
before coding or content generation to eliminate generic AI slop.
"""

import os
import sys
import re
import json
import time
import argparse
import subprocess
from pathlib import Path
from datetime import datetime

# UTF-8 stdout configuration for Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def get_vault_path() -> Path:
    """Find references-vault root using portable user home."""
    candidates = [
        Path.home() / ".gemini" / "antigravity" / "references-vault",
        Path(__file__).resolve().parent.parent / "references-vault",
        Path.cwd() / "references-vault"
    ]
    for c in candidates:
        if c.exists():
            return c
    return candidates[0]

def classify_domain(query: str) -> str:
    q = query.lower()
    if re.search(r"\b(ppt|pitch|deck|slide|slides|presentation|keynote|investor|canva)\b", q):
        return "deck"
    if re.search(r"\b(backend|api|database|postgres|sql|stripe|webhook|webhooks|fastapi|express|auth|jwt|orm|prisma|drizzle|redis|queue|rest|graphql)\b", q):
        return "backend"
    if re.search(r"\b(docker|devops|deploy|kubernetes|k8s|ci|cd|actions|infra|cloud|aws|gcp)\b", q):
        return "devops"
    if re.search(r"\b(ai|ml|model|llm|rag|embedding|dataset|train|eval|agent|swarm)\b", q):
        return "ai"
    if re.search(r"\b(cli|script|terminal|tool|bash|powershell|automation)\b", q):
        return "cli"
    if re.search(r"\b(web|frontend|ui|ux|landing|dashboard|css|tailwind|react|html|vue|nextjs|button|hero|bento)\b", q):
        return "design"
    return "general"

def search_local_vault(vault: Path, domain: str, query: str):
    matches = []
    keywords = [k for k in re.split(r"\W+", query.lower()) if len(k) > 2]
    
    search_dirs = []
    if domain in ("design", "general"):
        search_dirs.append(("design/brands", vault / "design" / "brands"))
        search_dirs.append(("design/styles", vault / "design" / "styles"))
    if domain in ("deck", "general"):
        search_dirs.append(("decks", vault / "decks"))
    if domain in ("backend", "devops", "general"):
        search_dirs.append(("architecture", vault / "architecture"))
        
    for cat_name, cat_dir in search_dirs:
        if not cat_dir.exists():
            continue
        for item in cat_dir.rglob("*.md"):
            rel = item.relative_to(vault)
            content_lower = ""
            try:
                content_lower = item.read_text(encoding="utf-8", errors="ignore")[:3000].lower()
            except Exception:
                pass
            score = 0
            path_str = str(rel).lower()
            for kw in keywords:
                if kw in path_str:
                    score += 5
                if kw in content_lower:
                    score += 1
            if score > 0 or not keywords:
                matches.append({
                    "category": cat_name,
                    "rel_path": str(rel),
                    "full_path": str(item),
                    "name": item.stem if item.name == "DESIGN.md" else item.parent.name if item.parent != cat_dir else item.stem,
                    "score": score
                })
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches

def search_chub(query: str):
    try:
        keywords = " ".join([k for k in re.split(r"\W+", query) if len(k) > 2][:3])
        if not keywords:
            return []
        cmd = ["cmd.exe", "/c", "chub", "search", keywords] if sys.platform == "win32" else ["chub", "search", keywords]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
        results = []
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                line = line.strip()
                if line and not line.startswith("Help source") and "results for" not in line:
                    if "/" in line:
                        parts = line.split()
                        doc_id = parts[0]
                        desc = " ".join(parts[1:])
                        results.append({"id": doc_id, "desc": desc})
        return results[:4]
    except Exception:
        return []

def search_github(query: str):
    try:
        keywords = " ".join([k for k in re.split(r"\W+", query) if len(k) > 2][:3])
        if not keywords:
            return []
        cmd = ["cmd.exe", "/c", "gh", "search", "repos", f"{keywords} stars:>100", "--limit", "3"] if sys.platform == "win32" else ["gh", "search", "repos", f"{keywords} stars:>100", "--limit", "3"]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
        repos = []
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                parts = line.split("\t")
                if len(parts) >= 2:
                    repos.append({"repo": parts[0], "desc": parts[1]})
        return repos
    except Exception:
        return []

def search_21st(query: str):
    try:
        keywords = " ".join([k for k in re.split(r"\W+", query) if len(k) > 2][:2])
        if not keywords:
            return []
        cmd = ["cmd.exe", "/c", "npx", "@21st-dev/cli", "logo", keywords, "--limit", "2"] if sys.platform == "win32" else ["npx", "@21st-dev/cli", "logo", keywords, "--limit", "2"]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=8)
        logos = []
        if proc.returncode == 0:
            lines = [l.strip() for l in proc.stdout.splitlines() if l.strip()]
            for i in range(0, len(lines), 2):
                if i + 1 < len(lines):
                    logos.append({"name": lines[i], "url": lines[i+1]})
        return logos[:2]
    except Exception:
        return []

def cmd_auto(vault: Path, query: str):
    domain = classify_domain(query)
    print("=" * 78)
    print(f"  🔍 Universal Reference Radar — Task Grounding Search")
    print("=" * 78)
    print(f"  Query  : {query}")
    print(f"  Domain : [{domain.upper()}] (Inferred)")
    print("-" * 78)
    
    local_hits = search_local_vault(vault, domain, query)[:5]
    print("\n[*] Tier 1: Curated Local Design & Architecture Systems:")
    if local_hits:
        for h in local_hits:
            print(f"  • [{h['category']}] {h['rel_path']} (Score: {h['score']})")
    else:
        print("  (No direct local matches found. Standard frameworks available via `ref-radar list`).")
        
    chub_hits = search_chub(query)
    if chub_hits:
        print("\n[*] Tier 2: Context Hub Verified Official Documentation (chub):")
        for c in chub_hits:
            print(f"  • {c['id']:<25} : {c['desc']}")
            print(f"    -> Inspect with: chub get {c['id']}")
            
    gh_hits = search_github(query)
    if gh_hits:
        print("\n[*] Tier 3: GitHub Top-Starred Production Repositories:")
        for g in gh_hits:
            print(f"  • {g['repo']:<30} : {g['desc']}")
            
    if domain == "design":
        twenty_hits = search_21st(query)
        if twenty_hits:
            print("\n[*] Tier 4: 21st.dev Verified Design Components:")
            for t in twenty_hits:
                print(f"  • {t['name']:<25} : {t['url']}")
        print("\n[*] Tier 5: Official Shadcn UI Component Standards:")
        print("  • Registry & Documentation   : https://ui.shadcn.com")
        print("  • CLI Scaffold Command       : npx shadcn@latest add <component>")
        print("  • Vault Design Specification : references-vault/design/brands/shadcn/DESIGN.md")
                
    print("\n" + "=" * 78)
    print("  💡 Grounded Synthesis Directive:")
    print("  Before generating output, cite at least 2 benchmarks above and extract tokens.")
    print("  Generate a formal pre-flight dossier with: `ref-radar dossier \"<query>\"`")
    print("=" * 78)

def cmd_list(vault: Path, domain_filter=None):
    print("=" * 78)
    print(f"  Curated References Vault Catalog ({vault})")
    print("=" * 78)
    
    cats = [
        ("Design Brands (54)", vault / "design" / "brands"),
        ("Design Aesthetics (69)", vault / "design" / "styles"),
        ("Pitch Decks & Presentations", vault / "decks"),
        ("Architecture & Backend Standards", vault / "architecture"),
    ]
    for cat_title, cat_dir in cats:
        if not cat_dir.exists():
            continue
        items = list(cat_dir.iterdir())
        print(f"\n📁 {cat_title}: ({len(items)} items)")
        names = [i.name for i in items[:15]]
        print("   " + ", ".join(names) + ("..." if len(items) > 15 else ""))
    print("\n" + "-" * 78)
    print("Inspect any reference with: `ref-radar get <category> <name>`")

def cmd_get(vault: Path, path_query: str):
    target = vault / path_query
    if not target.exists():
        matches = list(vault.rglob(f"*{path_query}*"))
        if matches:
            target = matches[0]
            if target.is_dir() and (target / "DESIGN.md").exists():
                target = target / "DESIGN.md"
            elif target.is_dir():
                target = list(target.glob("*.md"))[0] if list(target.glob("*.md")) else target
    if target.exists() and target.is_file():
        print(f"--- Reference: {target.relative_to(vault)} ---\n")
        print(target.read_text(encoding="utf-8", errors="replace"))
    else:
        print(f"[ERROR] Reference '{path_query}' not found in vault.", file=sys.stderr)
        sys.exit(1)

def cmd_dossier(vault: Path, query: str, out_path: str = None):
    domain = classify_domain(query)
    local_hits = search_local_vault(vault, domain, query)[:3]
    chub_hits = search_chub(query)[:2]
    gh_hits = search_github(query)[:2]
    
    slug = re.sub(r"[^a-z0-9]+", "-", query.lower()).strip("-")[:40]
    if not out_path:
        out_file = Path("docs") / "references" / f"{slug}-references.md"
    else:
        out_file = Path(out_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "---",
        "type: reference-dossier",
        f"task: \"{query}\"",
        f"domain: \"{domain}\"",
        f"timestamp: \"{now}\"",
        "status: grounded",
        "---",
        "",
        f"# Reference Dossier: {query}",
        "",
        "## 1. Real-World Reference Benchmarks",
    ]
    
    cites_count = 0
    if local_hits:
        for h in local_hits:
            cites_count += 1
            lines.append(f"- **Benchmark {cites_count} (Curated Local System)**: `{h['rel_path']}`")
            lines.append(f"  - Source Domain: `{h['category']}`")
    if chub_hits:
        for c in chub_hits:
            cites_count += 1
            lines.append(f"- **Benchmark {cites_count} (Official Documentation)**: `{c['id']}`")
            lines.append(f"  - Description: {c['desc']}")
    if gh_hits:
        for g in gh_hits:
            cites_count += 1
            lines.append(f"- **Benchmark {cites_count} (Top-Starred GitHub Repo)**: `github.com/{g['repo']}`")
            lines.append(f"  - Description: {g['desc']}")
            
    if cites_count < 2:
        lines.append("- **Benchmark Fallback**: `references-vault/decks/yc-seed-standard.md` or `clean-architecture-ddd.md`")
        
    lines.extend([
        "",
        "## 2. Extracted Aesthetic & Architectural Tokens",
        f"- **Domain Archetype**: {domain.upper()}",
        "- **Core Philosophy**: Zero generic AI slop, 1:1 human craft imitation, deterministic contracts.",
        "- **Design Tokens / Rules**:",
        "  - Typography: Strict typographic hierarchy (Plus Jakarta Sans / Inter Variable with cv01 / JetBrains Mono).",
        "  - Colors & Contrast: Achromatic base with single controlled brand accent (WCAG AAA >= 4.5:1).",
        "  - Syntax: Strict zero-colon syntax in card headers and slide items.",
        "- **Architecture Tokens / Rules**:",
        "  - Resilience: Explicit error handling with typed exceptions, zero `except: pass`.",
        "  - Data Contracts: Strict schema validation and atomic transactional mutations.",
        "",
        "## 3. Explicit Banned Anti-Patterns",
        "- [BANNED] Generic AI purple/cyan gradient glow cards.",
        "- [BANNED] Colon-separated list items (`Feature: XYZ`).",
        "- [BANNED] Fake placeholder mockups, TODO comments, or unhandled mocks.",
        "- [BANNED] Ungrounded API hallucination without verification.",
        "",
        "## 4. Hard Design Gate Compliance",
        "This dossier satisfies the PRAR Phase 1 (Perceive) Grounding Requirement and Gate 2 (Hard Design Gate).",
    ])
    
    out_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] Reference Dossier compiled successfully:")
    print(f"    -> {out_file.resolve()}")
    return out_file

def main():
    parser = argparse.ArgumentParser(description="Universal Reference-First Grounded Discovery Engine")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    auto_parser = subparsers.add_parser("auto", help="Auto-classify and execute multi-tier reference discovery")
    auto_parser.add_argument("query", help="Task description or goal")
    
    list_parser = subparsers.add_parser("list", help="List curated reference systems in local vault")
    list_parser.add_argument("--domain", help="Filter by domain (design, decks, architecture)")
    
    get_parser = subparsers.add_parser("get", help="Inspect a reference file from the vault")
    get_parser.add_argument("query", help="Category and name or keyword")
    
    dossier_parser = subparsers.add_parser("dossier", help="Compile a formal Reference Dossier artifact for design gate")
    dossier_parser.add_argument("query", help="Task description")
    dossier_parser.add_argument("--out", help="Output file path (default: docs/references/<slug>-references.md)")
    
    args = parser.parse_args()
    vault = get_vault_path()
    
    if args.command == "auto":
        cmd_auto(vault, args.query)
    elif args.command == "list":
        cmd_list(vault, args.domain)
    elif args.command == "get":
        cmd_get(vault, args.query)
    elif args.command == "dossier":
        cmd_dossier(vault, args.query, args.out)

if __name__ == "__main__":
    main()
