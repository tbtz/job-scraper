import json
import os
import sys

from scrapers import indeed, linkedin, stepstone
from mailer import send_jobs_mail

KEYWORDS = [
    "Fullstack Software Engineer",
    "Frontend",
    "Team Lead Software",
    "Engineering Manager",
]

SCRAPERS = [linkedin, stepstone, indeed]

SEEN_FILE = os.path.join(os.path.dirname(__file__), "seen_jobs.json")
MAX_SEEN = 5000


def load_seen():
    if not os.path.exists(SEEN_FILE):
        return set()
    with open(SEEN_FILE) as f:
        return set(json.load(f).get("links", []))


def save_seen(seen_links):
    links = list(seen_links)[-MAX_SEEN:]
    with open(SEEN_FILE, "w") as f:
        json.dump({"links": links}, f, indent=2)


def main():
    seen = load_seen()
    new_seen = set(seen)
    jobs_by_keyword = {}

    for keyword in KEYWORDS:
        new_jobs = []
        for scraper in SCRAPERS:
            for job in scraper.search(keyword):
                if job.link in seen or job.link in new_seen:
                    continue
                new_seen.add(job.link)
                new_jobs.append(job)
        if new_jobs:
            jobs_by_keyword[keyword] = new_jobs

    total_new = sum(len(v) for v in jobs_by_keyword.values())
    if total_new == 0:
        print("Keine neuen Jobs gefunden.")
        return 0

    print(f"{total_new} neue Jobs gefunden, sende E-Mail...")
    send_jobs_mail(jobs_by_keyword)
    save_seen(new_seen)
    print("E-Mail gesendet und seen_jobs.json aktualisiert.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
