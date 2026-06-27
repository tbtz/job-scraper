from bs4 import BeautifulSoup

from .common import Job, get

SEARCH_URL = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search"


def search(keyword, location="Germany", limit=25):
    """Scrape LinkedIn's public guest job search (no login required)."""
    jobs = []
    try:
        resp = get(SEARCH_URL, params={"keywords": keyword, "location": location, "start": 0})
        if resp.status_code != 200:
            return jobs
        soup = BeautifulSoup(resp.text, "html.parser")
        cards = soup.select("li")
        for card in cards[:limit]:
            title_el = card.select_one("h3.base-search-card__title")
            company_el = card.select_one("h4.base-search-card__subtitle")
            location_el = card.select_one("span.job-search-card__location")
            link_el = card.select_one("a.base-card__full-link")
            if not title_el or not link_el:
                continue
            link = link_el["href"].split("?")[0]
            jobs.append(
                Job(
                    title=title_el.get_text(strip=True),
                    company=company_el.get_text(strip=True) if company_el else "?",
                    location=location_el.get_text(strip=True) if location_el else location,
                    link=link,
                    source="LinkedIn",
                    keyword=keyword,
                )
            )
    except Exception as exc:
        print(f"[linkedin] error for '{keyword}': {exc}")
    return jobs
