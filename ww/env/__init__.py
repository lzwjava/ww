import os
import socket
import sys
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

DEFAULT_PROXY_URL = "http://127.0.0.1:7890"
PROXY_MODES = ("auto", "on", "off")
PROXY_KEYS = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "http_proxy",
    "https_proxy",
    "ALL_PROXY",
    "all_proxy",
)


def proxy_mode():
    """Proxy mode: `auto` (default), `on`, or `off` — from PROXY_MODE in .env."""
    mode = (os.environ.get("PROXY_MODE") or "auto").strip().lower()
    return mode if mode in PROXY_MODES else "auto"


def proxy_url():
    """Configured proxy: PROXY_URL > HTTP(S)_PROXY > 127.0.0.1:7890."""
    for key in ("PROXY_URL", "HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy"):
        val = (os.environ.get(key) or "").strip()
        if val:
            return val if "://" in val else f"http://{val}"
    return DEFAULT_PROXY_URL


def proxy_reachable(url, timeout=0.4):
    """Return True if the proxy endpoint in `url` accepts a TCP connection."""
    if not url:
        return False
    try:
        parsed = urlparse(url if "://" in url else f"http://{url}")
        host = parsed.hostname
        if not host:
            return False
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False


def apply_proxy_env(verbose=False):
    """Sync HTTP(S)_PROXY env vars with PROXY_MODE.

    - `on`   : always use the proxy (mainland China with Clash running)
    - `off`  : never use a proxy, even if one is exported (e.g. in Hong Kong)
    - `auto` : use the proxy only when its port is actually listening

    Child processes (git, curl, …) inherit the resulting env vars.
    """
    mode = proxy_mode()
    if mode == "off":
        for key in PROXY_KEYS:
            os.environ.pop(key, None)
        return

    url = proxy_url()
    if mode == "auto" and not proxy_reachable(url):
        for key in PROXY_KEYS:
            os.environ.pop(key, None)
        if verbose:
            print(
                f"[env] proxy {url} not listening — going direct "
                "(PROXY_MODE=auto; set PROXY_MODE=on to force)",
                file=sys.stderr,
            )
        return

    for key in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy"):
        os.environ[key] = url


def resolve_proxies(verbose=False):
    """requests-style proxy mapping for the current mode ({} means direct)."""
    apply_proxy_env(verbose=verbose)
    url = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY") or ""
    if not url:
        return {}
    return {"http": url, "https": url}


def drop_dead_proxies(verbose=False):
    """Backwards-compatible alias for `apply_proxy_env`."""
    apply_proxy_env(verbose=verbose)


def load_env():
    xdg_config = Path.home() / ".config" / "ww" / ".env"
    if xdg_config.is_file():
        load_dotenv(xdg_config, override=True)
    apply_proxy_env()
