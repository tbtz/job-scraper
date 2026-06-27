# job-scraper

Scraped täglich LinkedIn, StepStone und Indeed.de nach neuen Stellen für:
"Fullstack Software Engineer", "Frontend", "Team Lead Software", "Engineering Manager".
Neue (bisher unbekannte) Treffer werden per E-Mail (über Resend) verschickt.

Läuft lokal per launchd, nicht in der Cloud — Anthropics Cloud-Sandbox
blockiert ausgehende Verbindungen zu Job-Boards auf Netzwerkebene.

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Benötigte Umgebungsvariablen

- `RESEND_API_KEY` — API-Key von resend.com
- `MAIL_TO` — Empfänger-Adresse
- `MAIL_FROM` — Absenderadresse (optional, Default = `onboarding@resend.dev`)

## Ausführen

```
python3 main.py
```

Neu gefundene Jobs (nicht in `seen_jobs.json`) werden gemailt und danach lokal
in `seen_jobs.json` vermerkt.

## Tägliche Ausführung (launchd)

Eingerichtet über `~/Library/LaunchAgents/com.tom.jobscraper.plist`, läuft
täglich um 19:00 Uhr lokaler Zeit (solange der Mac an/wach ist). Logs unter
`launchd.log` / `launchd.error.log` in diesem Verzeichnis.

```
launchctl load ~/Library/LaunchAgents/com.tom.jobscraper.plist   # aktivieren
launchctl unload ~/Library/LaunchAgents/com.tom.jobscraper.plist # deaktivieren
launchctl start com.tom.jobscraper                               # sofort testen
```

## Hinweise

- LinkedIn/StepStone/Indeed ändern ihr HTML-Markup gelegentlich — falls ein
  Scraper plötzlich 0 Treffer liefert, müssen die CSS-Selektoren in
  `scrapers/*.py` angepasst werden.
- Scraping erfolgt ohne Login, nur über öffentlich zugängliche Suchseiten.
- Indeed.de blockiert die meisten automatisierten Requests (Security-Check);
  der Indeed-Scraper liefert daher oft 0 Treffer.
