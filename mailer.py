import html
import os

import requests

RESEND_API_URL = "https://api.resend.com/emails"
DEFAULT_FROM = "Job Scraper <onboarding@resend.dev>"

SOURCE_COLORS = {
    "LinkedIn": "#0a66c2",
    "StepStone": "#e2231a",
    "Indeed": "#003a9b",
}


def _plain_text(jobs_by_keyword):
    lines = []
    for keyword, jobs in jobs_by_keyword.items():
        if not jobs:
            continue
        lines.append(f"\n=== {keyword} ({len(jobs)}) ===\n")
        for job in jobs:
            lines.append(f"- {job.title} bei {job.company}, {job.location} [{job.source}]")
            lines.append(f"  {job.link}")
    return "\n".join(lines)


def _job_card_html(job):
    color = SOURCE_COLORS.get(job.source, "#666666")
    title = html.escape(job.title)
    company = html.escape(job.company)
    location = html.escape(job.location)
    return f"""
    <tr>
      <td style="padding:8px 12px;border-bottom:1px solid #f0f0f0;">
        <table width="100%" cellpadding="0" cellspacing="0">
          <tr>
            <td>
              <a href="{job.link}" style="font-size:14px;font-weight:600;color:#111827;text-decoration:none;">{title}</a>
              <span style="color:#9ca3af;font-size:13px;"> &middot; {company}, {location}</span>
            </td>
            <td align="right" style="white-space:nowrap;padding-left:8px;">
              <span style="background:{color};color:#ffffff;font-size:10px;font-weight:600;padding:2px 6px;border-radius:10px;">{job.source}</span>
            </td>
          </tr>
        </table>
      </td>
    </tr>
    """


def _html_body(jobs_by_keyword, total):
    sections = []
    for keyword, jobs in jobs_by_keyword.items():
        if not jobs:
            continue
        cards = "".join(_job_card_html(job) for job in jobs)
        sections.append(f"""
        <tr>
          <td style="padding:14px 0 4px 0;">
            <span style="font-size:16px;font-weight:700;color:#111827;">{html.escape(keyword)}</span>
            <span style="font-size:13px;color:#6b7280;"> &middot; {len(jobs)} neue Stelle{"n" if len(jobs) != 1 else ""}</span>
          </td>
        </tr>
        <tr><td><table width="100%" cellpadding="0" cellspacing="0">{cards}</table></td></tr>
        """)

    return f"""\
<!DOCTYPE html>
<html>
<head>
<meta name="color-scheme" content="light only">
<meta name="supported-color-schemes" content="light only">
<style>:root {{ color-scheme: light only; supported-color-schemes: light only; }}</style>
</head>
<body style="margin:0;padding:0;background:#ffffff;font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="background:#ffffff;padding:16px 0;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="background:#ffffff;border-radius:12px;padding:16px 24px;">
          <tr>
            <td>
              <span style="font-size:22px;font-weight:700;color:#111827;">🔎 {total} neue Job{"s" if total != 1 else ""} gefunden</span>
            </td>
          </tr>
          {"".join(sections)}
          <tr>
            <td style="padding-top:24px;border-top:1px solid #e5e7eb;color:#9ca3af;font-size:12px;">
              Täglicher Job-Scraper &middot; LinkedIn, StepStone, Indeed.de
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""


def send_jobs_mail(jobs_by_keyword):
    api_key = os.environ["RESEND_API_KEY"]
    mail_to = os.environ["MAIL_TO"]
    mail_from = os.environ.get("MAIL_FROM", DEFAULT_FROM)

    total = sum(len(v) for v in jobs_by_keyword.values())
    subject = f"{total} neue Jobs gefunden ({', '.join(jobs_by_keyword.keys())})"

    resp = requests.post(
        RESEND_API_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "from": mail_from,
            "to": [mail_to],
            "subject": subject,
            "text": _plain_text(jobs_by_keyword),
            "html": _html_body(jobs_by_keyword, total),
        },
        timeout=15,
    )
    resp.raise_for_status()
