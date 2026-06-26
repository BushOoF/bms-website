# BMS Smart Home — website

A single-page marketing site for BMS Smart Home that **opens with a cinematic
preview-video intro** and flows into a premium (navy + cyan) landing page:
hero, products, FAQ, a contact section, and a footer. A contact form captures
visitor **name + phone**, saves them locally, and forwards them to **Google Sheets**.

It's a tiny Flask app — static site + one lead-capture endpoint. No database, no
cloud services, no API keys. Designed to run on a **Raspberry Pi**.

```
Browser ──► Flask server (server.py) ──► leads.csv  +  Google Sheets (Apps Script)
            └── serves the static site
```

---

## ✨ What's inside

| Part | Description |
|------|-------------|
| **Intro** | Full-screen looping preview video (`assets/preview.mp4`) with brand, tagline and an "Войти на сайт" button. Falls back to an animated poster if the video is missing. |
| **Premium site** | Navy + cyan design: hero, products (crisp custom SVG icons), FAQ, a dedicated **contact section** and a multi-column footer — glass surfaces, glow accents, subtle motion. |
| **Lead capture** | Inline contact form (and a quick popup) collect **name + phone**, save to a local `leads.csv`, and forward to **Google Sheets**. See *Lead capture* below. |
| **Backend** | `server.py` — minimal Flask app: serves the site + `POST /api/lead`. |

---

## 📁 Project structure

```
BMS website/
├─ index.html              # site + intro markup
├─ style.css               # all styles (base + premium redesign at the bottom)
├─ script.js               # interactions + lead-form client
├─ server.py               # Flask server (static site + /api/lead)
├─ requirements.txt        # Flask, requests
├─ google-apps-script.gs   # paste into your Google Sheet to receive leads
├─ leads.csv               # auto-created: every submitted lead (git-ignored)
├─ deploy_to_pi.py         # one-command SSH deploy to the Raspberry Pi
├─ .env.example            # copy to .env to configure
├─ start.sh / start.bat    # one-command launch (creates venv, installs, runs)
├─ bms-smarthome.service   # systemd unit for Pi auto-start
├─ assets/                 # intro video + poster
├─ images/                 # logo, hero background, hero device
└─ backup_original/        # the original site before the rewrite
```

---

## 🚀 Run locally

**Windows:**
```powershell
.\start.bat
```
**Linux / macOS:**
```bash
./start.sh
```
Then open <http://localhost:8000>. The script creates a virtualenv, installs Flask +
requests, and runs the server. Stop with `Ctrl+C`.

> Want to see only the design? Open `index.html` directly in a browser — the page
> works; only the form submit needs the server running.

---

## 🥧 Deploy on the Raspberry Pi

The site is deployed at **`/home/pi/bms-website`** on the Pi
(`<pi-ip>`) and runs as a **systemd service** (`bms-smarthome`) that
auto-starts on boot — reachable at **http://<pi-ip>:8000**.

### Redeploy after changes (from the dev machine)
```bash
pip install paramiko          # once, into your local venv
PYTHONIOENCODING=utf-8 \
  PI_HOST=<pi-ip> PI_USER=pi PI_PASS=<password> \
  python deploy_to_pi.py
```
`deploy_to_pi.py` uploads the needed files, (re)builds the venv, installs/refreshes
the systemd unit, and restarts the service. It will **not** overwrite an existing
`.env` on the Pi (so your Sheets URL is preserved).

### Manage the service (on the Pi)
```bash
sudo systemctl restart bms-smarthome     # restart (e.g. after editing .env)
sudo systemctl status  bms-smarthome     # check it's running
journalctl -u bms-smarthome -f           # live logs
```

### Manual setup (if deploying by hand)
```bash
cd /home/pi/bms-website
./start.sh                               # creates venv + runs in the foreground
# or install autostart:
sudo cp bms-smarthome.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now bms-smarthome
```

---

## ⚙️ Configuration

Set via environment variables or a `.env` file (copy from `.env.example`):

| Variable | Default | Meaning |
|----------|---------|---------|
| `HOST` / `PORT` | `0.0.0.0` / `8000` | Web server bind address / port |
| `SHEETS_WEBHOOK_URL` | *(empty)* | Google Apps Script Web App URL for lead capture (see below) |

---

## 📥 Lead capture → Google Sheets

Both the inline contact form (bottom of the page) and the popup form send the
visitor's **name + phone** to `POST /api/lead`. The server:

1. **Always** appends the lead to `leads.csv` (UTF-8 with BOM, opens cleanly in
   Excel) — so a request is never lost, even with no internet or before Sheets
   is configured. This file is git-ignored and never served over the web.
2. **Forwards** it to your Google Sheet if `SHEETS_WEBHOOK_URL` is set.

### Connect Google Sheets (one time, ~3 min)

A plain "anyone-with-the-link" sheet can't receive server posts directly (Google
has no unauthenticated write API), so we use a tiny Apps Script Web App **bound to
your sheet**:

1. Open your Google Sheet → **Extensions → Apps Script**.
2. Delete the sample code and paste the contents of **`google-apps-script.gs`**
   (it already targets your sheet by ID).
3. **Deploy → New deployment → Web app**: *Execute as* **Me**, *Who has access*
   **Anyone**. Authorize, then copy the **Web app URL** (ends in `/exec`).
4. Put it on the Pi in `/home/pi/bms-website/.env`:
   ```
   SHEETS_WEBHOOK_URL=https://script.google.com/macros/s/AKfy....../exec
   ```
   then `sudo systemctl restart bms-smarthome`.

New submissions now appear as rows in the sheet. Until the URL is set, leads are
still safely captured in `leads.csv`.

---

## 🔧 Troubleshooting

| Symptom | Fix |
|---------|-----|
| Site not loading on the Pi | `sudo systemctl status bms-smarthome`; check logs with `journalctl -u bms-smarthome -e`. |
| Leads not in Google Sheet | They're still in `leads.csv`. Check `SHEETS_WEBHOOK_URL` is set and the service was restarted; open the Web app URL in a browser — it should return `{"ok":true,...}`. After editing the script, redeploy a **new version**. |
| Form says "Не удалось отправить" | The server is unreachable. Confirm `server.py` is running and `/api/lead` is reachable. |
| Intro video doesn't show | The animated poster fallback is used automatically; check that `assets/preview.mp4` exists and is H.264 MP4. |

---

© 2025 BMS Smart Home.
