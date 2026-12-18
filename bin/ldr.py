import sys
import subprocess

def main():
    args = sys.argv[1:]
    if args and args[0] in ("web", "app"):
        cmd = [sys.executable, "-m", "local_deep_research.web.app"] + args[1:]
        sys.exit(subprocess.call(cmd))
    elif args and args[0] == "mcp":
        cmd = [sys.executable, "-m", "local_deep_research.mcp"] + args[1:]
        sys.exit(subprocess.call(cmd))
    else:
        print("Local Deep Research (LDR) CLI")
        print("-------------------------------")
        print("Usage:")
        print("  ldr web              Start the LDR web interface")
        print("  ldr mcp              Start the LDR MCP server")
        print("  ldr-web              Direct access to LDR web server")
        print("  ldr-mcp              Direct access to LDR MCP server")
        print()
        if args and args[0] in ("-h", "--help"):
            sys.exit(0)
        sys.exit(0)

if __name__ == "__main__":
    main()
