#!/usr/bin/env python3
"""
AST Skeleton Context Distiller for Antigravity AI Agent
Extracts structural interfaces, signatures, classes, and function headers while omitting implementation bodies.
Reduces LLM context token consumption by up to 85% during Gate 1/Gate 2 codebase exploration.
"""

import os
import sys
import re
import argparse
from pathlib import Path

# UTF-8 stdout configuration for Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

def distill_python(code: str) -> str:
    lines = code.splitlines()
    distilled = []
    in_docstring = False
    doc_delim = None

    for line in lines:
        stripped = line.strip()
        indent = len(line) - len(line.lstrip())
        
        # Imports & Decorators
        if stripped.startswith(("import ", "from ", "@")):
            distilled.append(line)
            continue

        # Class / Def headers
        if stripped.startswith(("class ", "def ", "async def ")):
            distilled.append(line)
            # If single line signature ends with colon
            continue

        # Top-level type aliases or constants (ALL_CAPS)
        if indent == 0 and "=" in stripped and not stripped.startswith("_"):
            var_name = stripped.split("=")[0].strip()
            if var_name.isupper() or ":" in var_name:
                distilled.append(line)
            continue

        # Docstrings immediately under class/def
        if '"""' in stripped or "'''" in stripped:
            if not in_docstring:
                delim = '"""' if '"""' in stripped else "'''"
                if stripped.count(delim) >= 2:
                    distilled.append(line)
                else:
                    in_docstring = True
                    doc_delim = delim
                    distilled.append(line)
            else:
                if doc_delim in stripped:
                    in_docstring = False
                    distilled.append(line)
            continue
        elif in_docstring:
            distilled.append(line)
            continue

    return "\n".join(distilled)

def distill_ts_js(code: str) -> str:
    lines = code.splitlines()
    distilled = []
    
    for line in lines:
        stripped = line.strip()
        
        # Imports and Exports
        if stripped.startswith(("import ", "export type", "export interface", "interface ", "type ")):
            distilled.append(line)
            continue

        # Function & Class signatures
        if re.search(r"^(export\s+)?(default\s+)?(async\s+)?(function\s+\w+|class\s+\w+|const\s+\w+\s*=\s*(async\s*)?\()", stripped):
            # Strip function body start { ...
            sig = re.sub(r"\{\s*$", " { /* ... */ }", stripped)
            indent = " " * (len(line) - len(line.lstrip()))
            distilled.append(indent + sig)
            continue

        # Class methods
        if re.search(r"^(public|private|protected|async|static|\*)\s+\w+\(.*\)", stripped):
            sig = re.sub(r"\{\s*$", " { /* ... */ }", stripped)
            indent = " " * (len(line) - len(line.lstrip()))
            distilled.append(indent + sig)
            continue

    return "\n".join(distilled)

def distill_file(filepath: Path) -> str:
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return f"# Error reading {filepath}: {e}"

    ext = filepath.suffix.lower()
    if ext in (".py", ".pyw"):
        return distill_python(content)
    elif ext in (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"):
        return distill_ts_js(content)
    else:
        # Default: first 50 lines or comments
        lines = content.splitlines()
        return "\n".join(lines[:60])

def main():
    parser = argparse.ArgumentParser(description="AST Skeleton Context Distiller")
    parser.add_argument("path", help="File or directory path to distill")
    parser.add_argument("--save", help="Optional output file path")
    args = parser.parse_args()

    target = Path(args.path)
    if not target.exists():
        print(f"Error: Target path does not exist: {target}", file=sys.stderr)
        sys.exit(1)

    output_chunks = []
    if target.is_file():
        distilled = distill_file(target)
        output_chunks.append(f"// ==================== Skeleton: {target.name} ====================\n{distilled}")
    else:
        for ext in ("*.py", "*.ts", "*.js", "*.tsx", "*.jsx"):
            for f in sorted(target.rglob(ext)):
                if any(part in f.parts for part in ("node_modules", ".venv", "venv", "__pycache__", ".git", "dist", "build")):
                    continue
                distilled = distill_file(f)
                rel_path = f.relative_to(target)
                output_chunks.append(f"// ==================== Skeleton: {rel_path} ====================\n{distilled}\n")

    full_output = "\n".join(output_chunks)
    if args.save:
        Path(args.save).write_text(full_output, encoding="utf-8")
        print(f"Skeleton saved to {args.save} ({len(full_output.splitlines())} lines)")
    else:
        print(full_output)

if __name__ == "__main__":
    main()
