# job-scraper

Scraped täglich LinkedIn, StepStone und Indeed.de nach neuen Stellen für:
"Fullstack Software Engineer", "Frontend", "Team Lead Software", "Engineering Manager".
Neue (bisher unbekannte) Treffer werden per E-Mail über Outlook SMTP verschickt.

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Benötigte Umgebungsvariablen

- `SMTP_USER` — Outlook-Adresse (Absender & Login)
- `SMTP_PASS` — App-Passwort für den Outlook-Account
- `MAIL_TO` — Empfänger-Adresse (optional, Default = `SMTP_USER`)

## Ausführen

```
python3 main.py
```

Neu gefundene Jobs (nicht in `seen_jobs.json`) werden gemailt und danach in
`seen_jobs.json` vermerkt. Dieses File muss nach jedem Lauf committed/gepusht
werden, damit der nächste Lauf weiß, was schon gemeldet wurde.

## Hinweise

- LinkedIn/StepStone/Indeed ändern ihr HTML-Markup gelegentlich — falls ein
  Scraper plötzlich 0 Treffer liefert, müssen die CSS-Selektoren in
  `scrapers/*.py` angepasst werden.
- Scraping erfolgt ohne Login, nur über öffentlich zugängliche Suchseiten.
