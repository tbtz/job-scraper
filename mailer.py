import os

import requests

RESEND_API_URL = "https://api.resend.com/emails"
DEFAULT_FROM = "Job Scraper <onboarding@resend.dev>"


def send_jobs_mail(jobs_by_keyword):
    api_key = os.environ["RESEND_API_KEY"]
    mail_to = os.environ["MAIL_TO"]
    mail_from = os.environ.get("MAIL_FROM", DEFAULT_FROM)

    total = sum(len(v) for v in jobs_by_keyword.values())
    subject = f"{total} neue Jobs gefunden ({', '.join(jobs_by_keyword.keys())})"

    lines = []
    for keyword, jobs in jobs_by_keyword.items():
        if not jobs:
            continue
        lines.append(f"\n=== {keyword} ({len(jobs)}) ===\n")
        for job in jobs:
            lines.append(f"- {job.title} bei {job.company}, {job.location} [{job.source}]")
            lines.append(f"  {job.link}")
    body = "\n".join(lines)

    resp = requests.post(
        RESEND_API_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "from": mail_from,
            "to": [mail_to],
            "subject": subject,
            "text": body,
        },
        timeout=15,
    )
    resp.raise_for_status()
