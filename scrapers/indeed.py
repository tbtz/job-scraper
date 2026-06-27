from bs4 import BeautifulSoup

from .common import Job, get

SEARCH_URL = "https://de.indeed.com/jobs"


def search(keyword, location="Deutschland", limit=25):
    """Scrape Indeed.de's public search results page.

    Indeed actively rate-limits/blocks repeated scraping, so failures
    (non-200 responses, captchas) are swallowed and just yield no
    results rather than crashing the run.
    """
    jobs = []
    try:
        resp = get(SEARCH_URL, params={"q": keyword, "l": location})
        if resp.status_code != 200:
            return jobs
        soup = BeautifulSoup(resp.text, "html.parser")
        cards = soup.select("div.job_seen_beacon") or soup.select("a.tapItem")
        for card in cards[:limit]:
            title_el = card.select_one("h2.jobTitle a") or card.select_one("a.jcs-JobTitle")
            company_el = card.select_one("span.companyName")
            location_el = card.select_one("div.companyLocation")
            if not title_el:
                continue
            link = title_el.get("href", "")
            if link.startswith("/"):
                link = "https://de.indeed.com" + link
            if not link:
                continue
            jobs.append(
                Job(
                    title=title_el.get_text(strip=True),
                    company=company_el.get_text(strip=True) if company_el else "?",
                    location=location_el.get_text(strip=True) if location_el else location,
                    link=link.split("&")[0],
                    source="Indeed",
                    keyword=keyword,
                )
            )
    except Exception as exc:
        print(f"[indeed] error for '{keyword}': {exc}")
    return jobs
