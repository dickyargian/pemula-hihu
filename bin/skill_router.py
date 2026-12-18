#!/usr/bin/env python3
"""
Autonomous Skill Router for Antigravity AI Agent
Provides dynamic skill search, inspection, on-demand loading, and vault management.
"""

import os
import sys
import json
import shutil
import re
from pathlib import Path

# Ensure UTF-8 output on Windows console
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

USER_HOME = Path(os.environ.get("USERPROFILE", Path.home()))
ACTIVE_CONFIG_DIR = USER_HOME / ".gemini" / "config" / "skills"
ACTIVE_REGISTRY_DIR = USER_HOME / ".gemini" / "antigravity" / "skills"
VAULT_DIR = USER_HOME / ".gemini" / "antigravity" / "skills-vault"
BUILTIN_DIR = USER_HOME / ".gemini" / "antigravity" / "builtin" / "skills"

def parse_frontmatter(skill_md_path):
    """Extract name and description from SKILL.md frontmatter."""
    if not skill_md_path.exists():
        return "", ""
    try:
        with open(skill_md_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read(4096)
        
        name = ""
        desc = ""
        if content.startswith("---"):
            parts = content.split("---", 2)
            if len(parts) >= 3:
                fm = parts[1]
                name_match = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
                if name_match:
                    name = name_match.group(1).strip().strip("'\"")
                desc_match = re.search(r"^description:\s*(?:>-|>)?\s*(.+?)(?=\n[a-z_]+:|\Z)", fm, re.DOTALL | re.MULTILINE)
                if desc_match:
                    desc = " ".join(desc_match.group(1).split())
        if not name:
            name = skill_md_path.parent.name
        return name, desc
    except Exception:
        return skill_md_path.parent.name, ""

def scan_all_skills():
    """Scan active, vault, and built-in skills."""
    skills = {}
    
    # Scan active
    if ACTIVE_CONFIG_DIR.exists():
        for item in ACTIVE_CONFIG_DIR.iterdir():
            if item.is_dir():
                s_md = item / "SKILL.md"
                name, desc = parse_frontmatter(s_md)
                skills[item.name.lower()] = {
                    "id": item.name,
                    "name": name or item.name,
                    "description": desc,
                    "status": "active",
                    "path": str(s_md),
                    "dir": str(item)
                }

    # Scan vault
    if VAULT_DIR.exists():
        for item in VAULT_DIR.iterdir():
            if item.is_dir():
                s_md = item / "SKILL.md"
                name, desc = parse_frontmatter(s_md)
                key = item.name.lower()
                if key not in skills:
                    skills[key] = {
                        "id": item.name,
                        "name": name or item.name,
                        "description": desc,
                        "status": "vault",
                        "path": str(s_md),
                        "dir": str(item)
                    }

    # Scan built-in
    if BUILTIN_DIR.exists():
        for item in BUILTIN_DIR.iterdir():
            if item.is_dir():
                s_md = item / "SKILL.md"
                name, desc = parse_frontmatter(s_md)
                key = item.name.lower()
                if key not in skills:
                    skills[key] = {
                        "id": item.name,
                        "name": name or item.name,
                        "description": desc,
                        "status": "builtin",
                        "path": str(s_md),
                        "dir": str(item)
                    }
                    
    return skills

def cmd_search(query):
    """Search skills by keyword or relevance."""
    if not query:
        print("Please specify a search query. Example: skill-router search tdd")
        return
    
    terms = query.lower().split()
    skills = scan_all_skills()
    results = []

    for key, data in skills.items():
        score = 0
        name = data["name"].lower()
        desc = data["description"].lower()
        s_id = data["id"].lower()

        for t in terms:
            if t == s_id or t == name:
                score += 15
            elif t in s_id or t in name:
                score += 8
            if t in desc:
                score += 3
        
        if score > 0:
            results.append((score, data))

    results.sort(key=lambda x: x[0], reverse=True)
    
    print(f"\nFound {len(results)} skill(s) matching '{query}':\n" + "=" * 65)
    for score, item in results[:15]:
        status_tag = f"[{item['status'].upper()}]"
        print(f"{status_tag:<10} {item['id']:<30} (relevance: {score})")
        if item['description']:
            desc_short = (item['description'][:100] + '...') if len(item['description']) > 100 else item['description']
            print(f"           Description: {desc_short}")
        print(f"           Path: {item['path']}")
        print("-" * 65)
    
    if len(results) > 15:
        print(f"... and {len(results) - 15} more skills.")
    print("\nTip: Use 'skill-router read <skill-id>' to view instructions, or 'skill-router load <skill-id>' to activate.")

def cmd_read(skill_id):
    """Print the contents of a skill's SKILL.md."""
    skills = scan_all_skills()
    key = skill_id.lower()
    if key not in skills:
        print(f"Skill '{skill_id}' not found.")
        return
    item = skills[key]
    path = Path(item["path"])
    if not path.exists():
        print(f"SKILL.md not found at {path}")
        return
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        print(f"\n--- SKILL: {item['id']} ({item['status']}) ---")
        print(f"Path: {item['path']}\n")
        print(f.read())

def cmd_load(skill_id):
    """Load a skill from vault into active config."""
    skills = scan_all_skills()
    key = skill_id.lower()
    if key not in skills:
        print(f"Skill '{skill_id}' not found in vault or active skills.")
        return
    item = skills[key]
    if item["status"] == "active":
        print(f"Skill '{item['id']}' is already ACTIVE.")
        return
    if item["status"] == "builtin":
        print(f"Skill '{item['id']}' is a BUILTIN skill (always available).")
        return

    src = Path(item["dir"])
    dst_cfg = ACTIVE_CONFIG_DIR / item["id"]
    dst_reg = ACTIVE_REGISTRY_DIR / item["id"]

    if not dst_cfg.exists():
        shutil.copytree(src, dst_cfg)
    if not dst_reg.exists():
        shutil.copytree(src, dst_reg)

    print(f"[SUCCESS] Skill '{item['id']}' loaded from vault into active skills!")
    print(f"Active location: {dst_cfg}")

def cmd_unload(skill_id):
    """Unload an active skill into the vault."""
    skills = scan_all_skills()
    key = skill_id.lower()
    if key not in skills:
        print(f"Skill '{skill_id}' not found.")
        return
    item = skills[key]
    if item["status"] != "active":
        print(f"Skill '{item['id']}' is not currently active ({item['status']}).")
        return

    src = Path(item["dir"])
    dst_vault = VAULT_DIR / item["id"]
    if not dst_vault.exists():
        shutil.copytree(src, dst_vault)

    # remove from active
    cfg_path = ACTIVE_CONFIG_DIR / item["id"]
    reg_path = ACTIVE_REGISTRY_DIR / item["id"]
    if cfg_path.exists():
        shutil.rmtree(cfg_path)
    if reg_path.exists():
        shutil.rmtree(reg_path)

    print(f"[SUCCESS] Skill '{item['id']}' unloaded and returned to vault.")

def cmd_list(scope="summary"):
    """List skills by scope."""
    skills = scan_all_skills()
    active = [s for s in skills.values() if s["status"] == "active"]
    vault = [s for s in skills.values() if s["status"] == "vault"]
    builtin = [s for s in skills.values() if s["status"] == "builtin"]

    print("=" * 60)
    print("ANTIGRAVITY SKILL REGISTRY OVERVIEW")
    print("=" * 60)
    print(f"Active Skills (Prompt Injected): {len(active)} (Lean token budget)")
    print(f"Vault Skills (On-Demand):       {len(vault)} (Zero token cost)")
    print(f"Built-in Skills:                {len(builtin)}")
    print(f"Total Skills Available:         {len(skills)}")
    print("=" * 60)

    if scope in ("active", "all"):
        print("\nACTIVE SKILLS:")
        for s in sorted(active, key=lambda x: x["id"]):
            print(f"  * {s['id']}")
            
    if scope in ("vault", "all"):
        print("\nVAULT SKILLS (Sample):")
        for s in sorted(vault, key=lambda x: x["id"])[:20]:
            print(f"  * {s['id']}")
        if len(vault) > 20:
            print(f"  ... and {len(vault) - 20} more in vault.")

def main():
    if len(sys.argv) < 2:
        print("Usage: skill-router <command> [args]")
        print("Commands:")
        print("  search <query>     Search all skills (active, vault, builtin)")
        print("  read <skill-id>    View instructions of any skill")
        print("  load <skill-id>    Load a skill from vault into active config")
        print("  unload <skill-id>  Unload an active skill to vault")
        print("  list [active|vault|all] List skills")
        sys.exit(0)

    cmd = sys.argv[1].lower()
    arg = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    if cmd == "search":
        cmd_search(arg)
    elif cmd == "read":
        cmd_read(arg)
    elif cmd == "load":
        cmd_load(arg)
    elif cmd == "unload":
        cmd_unload(arg)
    elif cmd == "list":
        cmd_list(arg or "summary")
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)

if __name__ == "__main__":
    main()
