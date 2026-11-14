"""Collect small, attributed lemma-page candidates from Wiktionary.

This is a research aid, not an automatic translator or a production glossary
builder. Wiktionary text is CC BY-SA; preserve attribution and share-alike when
redistributing any adapted content. Run from the repository root:

    python ml/scripts/collect_wiktionary_candidates.py

Output: ml/experiments/wiktionary-candidates.jsonl
"""

from __future__ import annotations

import json
import time
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.error import HTTPError
from urllib.request import Request, urlopen


API = "https://en.wiktionary.org/w/api.php"
OUT = Path("ml/experiments/wiktionary-candidates.jsonl")
SOURCES = {
    "dua": "Category:Duala lemmas",
    "ewo": "Category:Ewondo lemmas",
}
USER_AGENT = "EdimaLexiconResearch/0.1 (https://github.com/HonluePetnou/edima; project maintainers)"
MIN_REQUEST_INTERVAL = 5.0
MAX_RETRIES = 5
_last_request_at = 0.0


def retry_delay(error: HTTPError, attempt: int) -> float:
    retry_after = error.headers.get("Retry-After")
    if retry_after:
        try:
            return max(1.0, float(retry_after))
        except ValueError:
            try:
                target = parsedate_to_datetime(retry_after)
                if target.tzinfo is None:
                    target = target.replace(tzinfo=timezone.utc)
                return max(1.0, (target - datetime.now(timezone.utc)).total_seconds())
            except (TypeError, ValueError):
                pass
    return max(MIN_REQUEST_INTERVAL, 5.0 * (2 ** attempt))


def api(params: dict[str, str]) -> dict:
    global _last_request_at
    url = f"{API}?{urlencode(params)}"
    request = Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(MAX_RETRIES + 1):
        since_last = time.monotonic() - _last_request_at
        if since_last < MIN_REQUEST_INTERVAL:
            time.sleep(MIN_REQUEST_INTERVAL - since_last)
        try:
            with urlopen(request, timeout=30) as response:
                _last_request_at = time.monotonic()
                return json.load(response)
        except HTTPError as error:
            _last_request_at = time.monotonic()
            if error.code not in (429, 503) or attempt == MAX_RETRIES:
                raise
            delay = retry_delay(error, attempt)
            print(f"Wiktionary returned HTTP {error.code}; retrying in {delay:.0f}s...")
            time.sleep(delay)
    raise RuntimeError("Wiktionary API retry loop ended unexpectedly")


def category_pages(category: str):
    continuation: dict[str, str] = {}
    while True:
        result = api({
            "action": "query",
            "list": "categorymembers",
            "cmtitle": category,
            "cmtype": "page",
            "cmlimit": "max",
            "format": "json",
            **continuation,
        })
        yield from result.get("query", {}).get("categorymembers", [])
        continuation = result.get("continue", {})
        if not continuation:
            break


def page_source(title: str) -> tuple[str, str]:
    result = api({
        "action": "query",
        "prop": "revisions",
        "titles": title,
        "rvprop": "ids|timestamp|content",
        "rvslots": "main",
        "format": "json",
        "formatversion": "2",
    })
    page = result["query"]["pages"][0]
    revision = page["revisions"][0]
    content = revision.get("slots", {}).get("main", {}).get("content", "")
    return content, revision.get("timestamp", "")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    if OUT.exists():
        with OUT.open(encoding="utf-8") as existing:
            for line in existing:
                try:
                    row = json.loads(line)
                    seen.add((row["language"], row["lemma_candidate"]))
                except (json.JSONDecodeError, KeyError):
                    continue
    added = 0
    for language, category in SOURCES.items():
        for page in category_pages(category):
            title = page["title"]
            if (language, title) in seen:
                continue
            content, timestamp = page_source(title)
            row = {
                "language": language,
                "lemma_candidate": title,
                "page_wikitext": content,
                "source_url": f"https://en.wiktionary.org/wiki/{title.replace(' ', '_')}",
                "revision_timestamp": timestamp,
                "license": "CC BY-SA 4.0; verify page-specific notices",
                "attribution": "Wiktionary contributors",
                "review_status": "candidate_unreviewed",
                "notes": "Raw page content for human curation; do not publish as a verified translation.",
            }
            # Append immediately so an interrupted run can be resumed safely.
            with OUT.open("a", encoding="utf-8", newline="\n") as output:
                output.write(json.dumps(row, ensure_ascii=False) + "\n")
            seen.add((language, title))
            added += 1
    print(f"Added {added} lemma candidates ({len(seen)} total) into {OUT}")


if __name__ == "__main__":
    main()
