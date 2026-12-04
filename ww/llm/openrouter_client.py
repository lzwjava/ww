import json
import os

import requests


def _proxy_env():
    """Return the configured proxy URL from the environment, if any."""
    for var in ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy"):
        val = os.environ.get(var, "")
        if val:
            return var, val
    return None, ""


def _check_proxy():
    from ww.env import proxy_reachable

    var, val = _proxy_env()
    if not val:
        return "No proxy configured"
    if proxy_reachable(val):
        return f"{var}={val} (reachable)"
    return f"{var}={val} (UNREACHABLE)"


def _post_session():
    """Build a session that only uses a proxy when it is actually listening.

    Avoids hard failures when a stale `HTTP_PROXY=http://127.0.0.1:7890` from
    `.env` (or macOS system proxy settings) points at a Clash instance that is
    not running — e.g. after moving to a region where no proxy is needed.
    """
    from ww.env import drop_dead_proxies, proxy_reachable

    drop_dead_proxies()
    session = requests.Session()
    session.trust_env = False  # proxy already resolved above
    ca_bundle = os.environ.get("REQUESTS_CA_BUNDLE") or os.environ.get("CURL_CA_BUNDLE")
    if ca_bundle:
        session.verify = ca_bundle
    _, val = _proxy_env()
    if val and proxy_reachable(val):
        session.proxies.update({"http": val, "https": val})
    return session


def _post(url, **kwargs):
    """POST with a reachable proxy, falling back to a direct connection."""
    session = _post_session()
    try:
        return session.post(url, **kwargs)
    except (requests.exceptions.ProxyError, requests.exceptions.ConnectionError):
        if not session.proxies:
            raise
        # Proxy died between the reachability check and the request: go direct.
        session.proxies.clear()
        return session.post(url, **kwargs)


def call_openrouter_api_with_messages(
    messages, model=None, max_tokens=None, debug=False
):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise Exception("OPENROUTER_API_KEY environment variable is not set")

    if model is None:
        model = os.getenv("MODEL")
    if not model:
        raise Exception("MODEL not specified and MODEL env var is not set")

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    data = {"model": model, "messages": messages}
    if max_tokens is not None:
        data["max_tokens"] = max_tokens

    if debug:
        print(f"Request URL: {url}")
        print(f"Request Data: {data}")

    response = _post(url, headers=headers, json=data, timeout=(5, 30))
    if debug:
        print(f"Response Status: {response.status_code}")
        print(f"Response: {response.text}")

    if not response.ok:
        proxy_info = _check_proxy()
        raise Exception(
            f"OpenRouter API error: HTTP {response.status_code}\n"
            f"  Model: {model}\n"
            f"  max_tokens: {max_tokens}\n"
            f"  Proxy: {proxy_info}\n"
            f"  Response: {response.text[:1000]}"
        )

    body = response.json()
    finish_reason = body.get("choices", [{}])[0].get("finish_reason")
    message = body.get("choices", [{}])[0].get("message", {})
    content = message.get("content") or message.get("reasoning")

    if not content:
        proxy_info = _check_proxy()
        raise Exception(
            f"OpenRouter API returned empty content.\n"
            f"  Model: {model}\n"
            f"  max_tokens: {max_tokens}\n"
            f"  finish_reason: {finish_reason}\n"
            f"  HTTP: {response.status_code}\n"
            f"  Proxy: {proxy_info}\n"
            f"  Full response: {response.text[:1000]}"
        )

    if message.get("content") is None and message.get("reasoning"):
        print(
            f"[warn] Model '{model}' returned reasoning-only output "
            f"(content was null, finish_reason={finish_reason}). "
            f"Falling back to reasoning text."
        )

    return content


def call_openrouter_api(prompt, model=None, max_tokens=None, debug=False):
    messages = [{"role": "user", "content": prompt}]
    return call_openrouter_api_with_messages(messages, model, max_tokens, debug)


def _resolve_model(model):
    if model is None:
        model = os.getenv("MODEL")
    if not model:
        raise Exception("MODEL not specified and MODEL env var is not set")
    return model


def _extract_delta_text(payload):
    try:
        chunk = json.loads(payload)
    except json.JSONDecodeError:
        return None
    choices = chunk.get("choices") or []
    if not choices:
        return None
    delta = choices[0].get("delta") or {}
    return delta.get("content")


def stream_openrouter_api_with_messages(
    messages, model=None, max_tokens=None, debug=False
):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise Exception("OPENROUTER_API_KEY environment variable is not set")

    model = _resolve_model(model)

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
    }

    data = {"model": model, "messages": messages, "stream": True}
    if max_tokens is not None:
        data["max_tokens"] = max_tokens

    if debug:
        print(f"Request URL: {url}")
        print(f"Request Data: {data}")

    response = _post(url, headers=headers, json=data, stream=True, timeout=30)
    if not response.ok:
        raise Exception(f"Error: {response.status_code} - {response.text}")

    for raw in response.iter_lines():
        if not raw:
            continue
        line = raw.decode("utf-8", errors="replace")
        if not line.startswith("data: "):
            continue
        payload = line[len("data: ") :].strip()
        if payload == "[DONE]":
            break
        text = _extract_delta_text(payload)
        if text:
            yield text


def stream_openrouter_api(prompt, model=None, max_tokens=None, debug=False):
    messages = [{"role": "user", "content": prompt}]
    yield from stream_openrouter_api_with_messages(messages, model, max_tokens, debug)
