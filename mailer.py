import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_HOST = "smtp.office365.com"
SMTP_PORT = 587


def send_jobs_mail(jobs_by_keyword):
    smtp_user = os.environ["SMTP_USER"]
    smtp_pass = os.environ["SMTP_PASS"]
    mail_to = os.environ.get("MAIL_TO", smtp_user)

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

    msg = MIMEMultipart()
    msg["From"] = smtp_user
    msg["To"] = mail_to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.sendmail(smtp_user, mail_to, msg.as_string())
