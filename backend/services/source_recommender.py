"""Validation helpers and caching for curated agricultural reference links."""

from __future__ import annotations

import asyncio
import ipaddress
import time
from typing import Dict, List, Optional
from urllib.parse import urlparse

import httpx

# In-memory 24-hour cache: url -> {"availability": str, "last_checked_at": float, "final_url": str}
CACHE_TTL_SECONDS = 86400  # 24 hours
_SOURCE_CHECK_CACHE: Dict[str, Dict[str, Any]] = {}


def _is_safe_public_url(url: str) -> bool:
    """Accept only public HTTPS destinations."""
    try:
        parsed = urlparse(url)
        hostname = (parsed.hostname or "").lower()
        if parsed.scheme != "https" or not hostname:
            return False
        if hostname in {"localhost", "localhost.localdomain"} or hostname.endswith(".local"):
            return False
        try:
            address = ipaddress.ip_address(hostname)
            if address.is_private or address.is_loopback or address.is_link_local:
                return False
        except ValueError:
            pass
        return True
    except ValueError:
        return False


async def check_source_link(
    source: Dict[str, str], client: Optional[httpx.AsyncClient] = None
) -> Dict[str, str]:
    """
    Checks source availability, respecting 24-hour cache.
    Never marks a failed or unchecked URL as verified.
    Status values: 'Checked', 'Publisher blocked automated check', 'Unavailable'.
    """
    url = source.get("url", "").strip()
    result = dict(source)
    now = time.time()

    if not url or not _is_safe_public_url(url):
        result["availability"] = "Unavailable"
        result["last_checked_at"] = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(now))
        return result

    # Check 24-hour cache
    cached = _SOURCE_CHECK_CACHE.get(url)
    if cached and (now - cached["timestamp"]) < CACHE_TTL_SECONDS:
        result["availability"] = cached["availability"]
        result["url"] = cached.get("final_url", url)
        result["last_checked_at"] = cached["last_checked_at"]
        return result

    close_client = False
    if client is None:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) LeafCareAI/1.0 (Agricultural Link Checker)",
            "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.5",
        }
        client = httpx.AsyncClient(
            timeout=httpx.Timeout(4.0, connect=2.5),
            follow_redirects=True,
            headers=headers,
        )
        close_client = True

    availability = "Unavailable"
    final_url = url

    try:
        response = await client.get(url)
        final_url = str(response.url)
        final_path = urlparse(final_url).path.casefold()

        if any(marker in final_path for marker in ("/login", "/signin", "/sign-in", "/account")):
            availability = "Unavailable"
        elif response.status_code < 400:
            availability = "Checked"
        elif response.status_code in {401, 403}:
            availability = "Publisher blocked automated check"
        else:
            availability = "Unavailable"
    except httpx.TimeoutException:
        availability = "Unavailable"
    except httpx.HTTPError:
        availability = "Unavailable"
    except Exception:
        availability = "Unavailable"
    finally:
        if close_client:
            await client.aclose()

    timestamp_str = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime(now))
    _SOURCE_CHECK_CACHE[url] = {
        "availability": availability,
        "final_url": final_url,
        "timestamp": now,
        "last_checked_at": timestamp_str,
    }

    result["availability"] = availability
    result["url"] = final_url
    result["last_checked_at"] = timestamp_str
    return result


async def filter_reachable_sources(
    sources: List[Dict[str, str]], timeout_seconds: float = 4.0
) -> List[Dict[str, str]]:
    """
    Check all sources with concurrency limit and 24-hour cache.
    Returns list of source dicts with explicit 'availability' and 'last_checked_at'.
    """
    if not sources:
        return []

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) LeafCareAI/1.0 (Agricultural Link Checker)",
        "Accept": "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.5",
    }
    semaphore = asyncio.Semaphore(6)

    async with httpx.AsyncClient(
        timeout=httpx.Timeout(timeout_seconds, connect=2.5),
        follow_redirects=True,
        headers=headers,
    ) as client:
        async def check_with_sem(src):
            async with semaphore:
                return await check_source_link(src, client=client)

        results = await asyncio.gather(*(check_with_sem(src) for src in sources))

    return list(results)
