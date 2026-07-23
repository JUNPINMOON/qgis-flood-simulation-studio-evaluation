"""Crawl a small, public design-reference set for pattern analysis.

This script is deliberately narrow: no authentication, no deep crawl, no code
harvesting, no third-party asset download, and no output committed to the repo.
It creates local Markdown snapshots only so a reviewer can compare information
architecture and visual-system language before creating an original design.
"""

from __future__ import annotations

import argparse
import asyncio
import urllib.robotparser
from pathlib import Path
from urllib.parse import urlparse

from crawl4ai import AsyncWebCrawler, BrowserConfig, CacheMode, CrawlerRunConfig


REFERENCE_URLS = {
    "magicui-bento-grid": "https://magicui.design/docs/components/bento-grid",
    "shadcn-theming": "https://ui.shadcn.com/docs/theming",
    "flowbite-blocks": "https://flowbite.com/blocks/",
}
ALLOWED_HOSTS = {"magicui.design", "ui.shadcn.com", "flowbite.com"}
USER_AGENT = "QGISFloodScreeningReferenceStudy/1.0 (+local design research)"


def allowed_by_robots(url: str) -> bool:
    parsed = urlparse(url)
    robots = urllib.robotparser.RobotFileParser()
    robots.set_url(f"{parsed.scheme}://{parsed.netloc}/robots.txt")
    try:
        robots.read()
    except OSError:
        return False
    return robots.can_fetch(USER_AGENT, url)


async def crawl_one(crawler: AsyncWebCrawler, label: str, url: str, destination: Path) -> None:
    host = urlparse(url).netloc.lower()
    if host not in ALLOWED_HOSTS:
        raise ValueError(f"Host is not allowlisted: {host}")
    if not allowed_by_robots(url):
        print(f"SKIPPED robots.txt: {url}")
        return

    result = await crawler.arun(
        url=url,
        config=CrawlerRunConfig(cache_mode=CacheMode.BYPASS),
    )
    if not result.success:
        raise RuntimeError(f"Crawl failed for {url}: {result.error_message}")

    markdown = result.markdown.fit_markdown or result.markdown.raw_markdown
    destination.joinpath(f"{label}.md").write_text(markdown, encoding="utf-8")
    print(f"CRAWLED {label}: {len(markdown)} characters")


async def main(destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    browser = BrowserConfig(headless=True, verbose=False)
    async with AsyncWebCrawler(config=browser) as crawler:
        for label, url in REFERENCE_URLS.items():
            await crawl_one(crawler, label, url, destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("tmp/crawl4ai"))
    args = parser.parse_args()
    asyncio.run(main(args.output))
