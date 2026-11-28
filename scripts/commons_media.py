#!/usr/bin/env python3
"""Resolve Wikimedia Commons files to direct image bytes via the API."""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "whos-the-hoohoo/1.0 (quiz image fetch)"
API = "https://commons.wikimedia.org/w/api.php"
WIKI_API = "https://en.wikipedia.org/w/api.php"
TIMEOUT = 60
_LAST_CALL = 0.0
MIN_GAP_S = 1.0


def _throttle() -> None:
    global _LAST_CALL
    now = time.monotonic()
    wait = MIN_GAP_S - (now - _LAST_CALL)
    if wait > 0:
        time.sleep(wait)
    _LAST_CALL = time.monotonic()


def _api(params: dict, endpoint: str = API) -> dict:
    last_error: Exception | None = None
    for attempt in range(6):
        _throttle()
        url = endpoint + "?" + urllib.parse.urlencode({**params, "format": "json"})
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as error:
            last_error = error
            if error.code == 429 and attempt + 1 < 6:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last_error = error
            if attempt + 1 < 6:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"Commons API failed: {last_error}")


def file_exists(filename: str) -> bool:
    title = filename if filename.startswith("File:") else f"File:{filename}"
    data = _api({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "size"})
    page = next(iter(data["query"]["pages"].values()))
    return "missing" not in page


def search_filename(query: str) -> str | None:
    data = _api(
        {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srnamespace": "6",
            "srlimit": "5",
        }
    )
    hits = data.get("query", {}).get("search") or []
    if not hits:
        return None
    title = hits[0]["title"]
    return title.removeprefix("File:")


def download_bytes(filename: str, *, max_width: int = 800) -> bytes:
    """Download a resized JPEG/PNG from Commons; never uses Special:FilePath."""
    title = filename if filename.startswith("File:") else f"File:{filename}"
    data = _api(
        {
            "action": "query",
            "titles": title,
            "prop": "imageinfo",
            "iiprop": "url",
            "iiurlwidth": str(max_width),
        }
    )
    page = next(iter(data["query"]["pages"].values()))
    if "missing" in page:
        raise FileNotFoundError(f"Commons file not found: {filename}")

    info = page["imageinfo"][0]
    direct = info.get("thumburl") or info.get("url")
    if not direct:
        raise RuntimeError(f"No download URL for {filename}")

    _throttle()
    request = urllib.request.Request(direct, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return response.read()


def _summary_image(title: str) -> str:
    slug = urllib.parse.quote(title.replace(" ", "_"), safe="()_%")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{slug}"
    _throttle()
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return ""
    image = data.get("originalimage") or data.get("thumbnail") or {}
    return str(image.get("source") or "")


def wiki_lead_bytes(title: str, *, max_width: int = 800) -> bytes:
    """Lead picture of an English Wikipedia article, via the page thumbnail."""
    data = _api(
        {
            "action": "query",
            "titles": title,
            "redirects": "1",
            "prop": "pageimages",
            "piprop": "thumbnail",
            "pithumbsize": str(max_width),
        },
        WIKI_API,
    )
    page = next(iter(data["query"]["pages"].values()))
    direct = ""
    if "missing" not in page and "thumbnail" in page:
        direct = page["thumbnail"]["source"]
    if not direct:
        direct = _summary_image(title)
    if not direct:
        raise FileNotFoundError(f"Wikipedia article has no lead image: {title}")
    _throttle()
    request = urllib.request.Request(direct, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return response.read()