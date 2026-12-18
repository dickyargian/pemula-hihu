#!/usr/bin/env python3
"""
AgentMemory Background Daemon & Watchdog for Antigravity AI Agent
Ensures agentmemory worker is always running on localhost:3111.
Auto-restarts on failure, runs completely hidden in the background without UI interruption.
"""

import os
import sys
import time
import socket
import subprocess
import urllib.request
from pathlib import Path

# Paths & Configuration
USER_PROFILE = Path(os.environ.get("USERPROFILE", Path.home()))
GEMINI_DIR = USER_PROFILE / ".gemini" / "antigravity"
LOGS_DIR = GEMINI_DIR / "logs"
LOG_FILE = LOGS_DIR / "agentmemory_daemon.log"
OUTPUT_LOG = LOGS_DIR / "agentmemory.log"

NPM_AGENTMEMORY_CMD = USER_PROFILE / "AppData" / "Roaming" / "npm" / "agentmemory.cmd"
DAEMON_LOCK_PORT = 3110
CHECK_INTERVAL_SECONDS = 15

LOGS_DIR.mkdir(parents=True, exist_ok=True)

def log(msg: str):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}\n"
    try:
        if LOG_FILE.exists() and LOG_FILE.stat().st_size > 5 * 1024 * 1024:
            with open(LOG_FILE, "w", encoding="utf-8") as f:
                f.write(f"[{timestamp}] Log rotated.\n")
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line)
    except Exception:
        pass

def is_alive() -> bool:
    try:
        req = urllib.request.Request("http://127.0.0.1:3111/agentmemory/livez", headers={"User-Agent": "agentmemory-daemon"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            return resp.status == 200
    except Exception:
        return False

def spawn_agentmemory():
    log(f"Launching agentmemory via cmd.exe...")
    
    env = os.environ.copy()
    extra_paths = [
        str(USER_PROFILE / "AppData" / "Roaming" / "npm"),
        str(GEMINI_DIR / "bin"),
        r"C:\Program Files\nodejs",
        r"C:\Python314",
        r"C:\Python314\Scripts"
    ]
    current_path = env.get("PATH", "")
    for p in extra_paths:
        if p.lower() not in current_path.lower():
            current_path = f"{p};{current_path}"
    env["PATH"] = current_path

    if OUTPUT_LOG.exists() and OUTPUT_LOG.stat().st_size > 5 * 1024 * 1024:
        try:
            with open(OUTPUT_LOG, "w", encoding="utf-8") as f:
                f.write("Log rotated.\n")
        except Exception:
            pass

    out_file = open(OUTPUT_LOG, "a", encoding="utf-8", buffering=1)

    cmd = ["cmd.exe", "/c", str(NPM_AGENTMEMORY_CMD)]
    creationflags = 0
    if sys.platform == "win32":
        creationflags = 0x08000000  # CREATE_NO_WINDOW

    proc = subprocess.Popen(
        cmd,
        stdout=out_file,
        stderr=out_file,
        env=env,
        creationflags=creationflags
    )
    log(f"Spawned agentmemory process PID={proc.pid}")
    return proc

def main():
    lock_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        lock_socket.bind(("127.0.0.1", DAEMON_LOCK_PORT))
    except OSError:
        log("Daemon instance already active on port 3110. Exiting duplicate.")
        sys.exit(0)

    log("AgentMemory daemon watchdog started.")

    while True:
        try:
            if not is_alive():
                log("AgentMemory not responding on :3111. Initiating startup...")
                spawn_agentmemory()
                # Give it up to 15 seconds to start
                for _ in range(15):
                    time.sleep(1)
                    if is_alive():
                        log("AgentMemory is now healthy on :3111.")
                        break
            time.sleep(CHECK_INTERVAL_SECONDS)
        except Exception as e:
            log(f"Error in watchdog loop: {e}")
            time.sleep(CHECK_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
