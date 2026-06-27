from urllib.parse import quote

from bs4 import BeautifulSoup

from .common import Job, get

BASE_URL = "https://www.stepstone.de/jobs/{query}/in-deutschland"


def search(keyword, limit=25):
    """Scrape StepStone's public search results page.

    StepStone frequently changes markup, so several selector fallbacks
    are tried; if all fail the search returns an empty list instead of
    raising, so one site's layout change doesn't break the whole run.
    """
    jobs = []
    slug = quote(keyword.replace(" ", "-"))
    url = BASE_URL.format(query=slug)
    try:
        resp = get(url, params={"radius": 30})
        if resp.status_code != 200:
            return jobs
        soup = BeautifulSoup(resp.text, "html.parser")

        cards = soup.select("article[data-at='job-item']") or soup.select("article.res-1tnh4o0")
        for card in cards[:limit]:
            title_el = card.select_one("[data-at='job-item-title']") or card.select_one("a")
            company_el = card.select_one("[data-at='job-item-company-name']")
            location_el = card.select_one("[data-at='job-item-location']")
            if not title_el:
                continue
            link = title_el.get("href", "")
            if link and link.startswith("/"):
                link = "https://www.stepstone.de" + link
            if not link:
                continue
            jobs.append(
                Job(
                    title=title_el.get_text(strip=True),
                    company=company_el.get_text(strip=True) if company_el else "?",
                    location=location_el.get_text(strip=True) if location_el else "?",
                    link=link.split("?")[0],
                    source="StepStone",
                    keyword=keyword,
                )
            )
    except Exception as exc:
        print(f"[stepstone] error for '{keyword}': {exc}")
    return jobs
