"""`ww proxy` — choose how ww reaches the network: auto / on / off.

Store the choice in ~/.config/ww/.env so it survives across shells and
reboots:

    PROXY_MODE=auto          auto | on | off
    PROXY_URL=http://127.0.0.1:7890
"""

import os
import re
import sys
from pathlib import Path

from ww.env import (
    DEFAULT_PROXY_URL,
    PROXY_MODES,
    apply_proxy_env,
    proxy_mode,
    proxy_reachable,
    proxy_url,
)

ENV_FILE = Path.home() / ".config" / "ww" / ".env"


def _set_env(key, value):
    """Set key=value in the ww .env file (create the file/line if missing)."""
    path = ENV_FILE
    text = path.read_text() if path.is_file() else ""
    pattern = re.compile(rf"^{key}=.*$", re.MULTILINE)
    line = f"{key}={value}"
    if pattern.search(text):
        text = pattern.sub(line, text, count=1)
    else:
        if text and not text.endswith("\n"):
            text += "\n"
        text += f"{line}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    os.environ[key] = value


def _print_status():
    mode = proxy_mode()
    url = proxy_url()
    up = proxy_reachable(url)
    if mode == "off":
        effective = "off (direct)"
    elif mode == "auto":
        effective = f"proxy {url}" if up else "off (proxy not listening)"
    else:
        effective = f"proxy {url}" + ("" if up else "  [WARNING: not listening]")
    print("Proxy settings")
    print(f"  mode:      {mode}")
    print(f"  url:       {url}")
    print(f"  listening: {'yes' if up else 'no'}")
    print(f"  effective: {effective}")
    print(f"  env file:  {ENV_FILE}")


def _set_mode(mode):
    _set_env("PROXY_MODE", mode)
    apply_proxy_env()
    _print_status()


def _print_usage():
    print("Usage: ww proxy <status|auto|on|off|port N|url URL>")
    print("")
    print("  status    Show the current mode, proxy URL and whether it is up")
    print("  auto      Use the proxy only when it is listening (default)")
    print("  on        Always use the proxy")
    print("  off       Never use a proxy (direct connection)")
    print("  port N    Set the proxy port (default 7890) and enable auto")
    print("  url URL   Set the full proxy URL and enable auto")
    print("  reset     Back to http://127.0.0.1:7890 with auto")


def main():
    args = sys.argv[1:]
    cmd = (args[0] if args else "status").lower()

    if cmd in ("--help", "-h", "help"):
        _print_usage()
    elif cmd in ("", "status", "show"):
        _print_status()
    elif cmd in PROXY_MODES:
        _set_mode(cmd)
    elif cmd == "port":
        if len(args) < 2 or not args[1].isdigit():
            print("Usage: ww proxy port <number>   (e.g. ww proxy port 7890)")
            sys.exit(1)
        url = f"http://127.0.0.1:{args[1]}"
        _set_env("PROXY_URL", url)
        _set_mode("auto")
    elif cmd == "url":
        if len(args) < 2:
            print("Usage: ww proxy url <http://host:port>")
            sys.exit(1)
        url = args[1] if "://" in args[1] else f"http://{args[1]}"
        _set_env("PROXY_URL", url)
        _set_mode("auto")
    elif cmd == "reset":
        _set_env("PROXY_URL", DEFAULT_PROXY_URL)
        _set_mode("auto")
    else:
        print(f"Unknown proxy command: {cmd}")
        _print_usage()
        sys.exit(1)
