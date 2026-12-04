import os
import socket
import sys
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv

PROXY_KEYS = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "http_proxy",
    "https_proxy",
    "ALL_PROXY",
    "all_proxy",
)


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


def drop_dead_proxies(verbose=False):
    """Remove proxy env vars pointing at a port that is not listening.

    Lets the same `.env` work in mainland China (Clash running on 7890) and
    elsewhere (proxy off) without editing configs when you switch regions.
    """
    for key in PROXY_KEYS:
        val = os.environ.get(key)
        if val and not proxy_reachable(val):
            os.environ.pop(key, None)
            if verbose:
                print(
                    f"[env] ignoring unreachable proxy {key}={val}",
                    file=sys.stderr,
                )


def load_env():
    xdg_config = Path.home() / ".config" / "ww" / ".env"
    if xdg_config.is_file():
        load_dotenv(xdg_config, override=True)
    drop_dead_proxies()
