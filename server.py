#!/usr/bin/env python3
"""
BMS Smart Home — web server + lead-capture backend.

Serves the static marketing site and accepts contact-form submissions,
saving each lead to a local CSV and forwarding it to Google Sheets.

    Browser  ──►  this Flask server  ──►  leads.csv  +  Google Sheets (Apps Script)

Endpoints
    GET  /             static site (index.html, css, js, images, assets)
    POST /api/lead     save a lead {name, phone, source} → CSV + Google Sheets

Configuration (environment variables, all optional; or a .env file)
    HOST                bind address               (default: 0.0.0.0)
    PORT                bind port                  (default: 8000)
    SHEETS_WEBHOOK_URL  Google Apps Script Web App URL for lead capture
                        (leave blank to store leads only in leads.csv)
"""

import os
import re
import sys
import csv
import json
import datetime
import threading

import requests
from flask import Flask, request, send_from_directory, jsonify, abort

# Make console output tolerant of non-ASCII (Cyrillic names, em-dashes) on
# Windows terminals, which default to a legacy code page (cp1252/cp866) and
# would otherwise raise UnicodeEncodeError on print().
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001 - older/odd streams simply keep defaults
        pass

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_dotenv():
    """Load KEY=VALUE pairs from a .env file (if present) without extra deps.
    Real environment variables always take precedence."""
    path = os.path.join(BASE_DIR, ".env")
    if not os.path.isfile(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, val = line.partition("=")
                key, val = key.strip(), val.strip().strip('"').strip("'")
                os.environ.setdefault(key, val)
    except OSError:
        pass


_load_dotenv()

HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8000"))

# Lead capture → Google Sheets (Apps Script Web App URL). Leave blank to store
# leads only in the local CSV until you paste your webhook URL.
SHEETS_WEBHOOK_URL = os.environ.get("SHEETS_WEBHOOK_URL", "").strip()
LEADS_FILE = os.path.join(BASE_DIR, "leads.csv")
_leads_lock = threading.Lock()

# Files we never serve, even though they live next to the site.
BLOCKED_EXT = {".py", ".env", ".md", ".service", ".sh", ".bat", ".ps1",
               ".log", ".cfg", ".csv", ".gs"}

# --------------------------------------------------------------------------- #
# App
# --------------------------------------------------------------------------- #
app = Flask(__name__, static_folder=None)


@app.after_request
def add_cors(resp):
    """Allow the form to call the API even if hosted on another origin."""
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return resp


# ----------------------------- static site -------------------------------- #
@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/uz")
@app.route("/uz/")
def index_uz():
    return send_from_directory(BASE_DIR, "index-uz.html")


@app.route("/en")
@app.route("/en/")
def index_en():
    return send_from_directory(BASE_DIR, "index-en.html")


@app.route("/<path:path>")
def static_files(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in BLOCKED_EXT:
        abort(404)
    if not os.path.isfile(os.path.join(BASE_DIR, path)):
        abort(404)
    return send_from_directory(BASE_DIR, path)


# ----------------------------- leads -------------------------------------- #
def _save_lead_local(ts, name, phone, source):
    """Append a lead to leads.csv so a request is never lost, even offline.
    Uses utf-8-sig so Excel opens Cyrillic names correctly."""
    try:
        with _leads_lock:
            new_file = not os.path.isfile(LEADS_FILE)
            with open(LEADS_FILE, "a", newline="", encoding="utf-8-sig") as fh:
                writer = csv.writer(fh)
                if new_file:
                    writer.writerow(["timestamp", "name", "phone", "source"])
                writer.writerow([ts, name, phone, source])
        return True
    except OSError as exc:  # noqa: BLE001
        print(f"[lead] local save failed: {exc}")
        return False


def _forward_to_sheets(ts, name, phone, source):
    """POST the lead to the Google Apps Script Web App (if configured)."""
    if not SHEETS_WEBHOOK_URL:
        return (False, "not configured")
    try:
        r = requests.post(
            SHEETS_WEBHOOK_URL,
            json={"timestamp": ts, "name": name, "phone": phone, "source": source},
            timeout=12,
        )
        if r.status_code in (200, 201, 302):
            return (True, None)
        return (False, f"HTTP {r.status_code}")
    except requests.exceptions.RequestException as exc:
        print(f"[lead] sheets forward failed: {exc}")
        return (False, str(exc))


@app.route("/api/lead", methods=["POST", "OPTIONS"])
def lead():
    if request.method == "OPTIONS":
        return ("", 204)

    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()[:120]
    phone = (data.get("phone") or "").strip()[:40]
    source = (data.get("source") or "site").strip()[:40]
    digits = re.sub(r"\D", "", phone)

    if len(name) < 2 or len(digits) < 9:
        return jsonify(ok=False, error="invalid name or phone"), 400

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    saved_local = _save_lead_local(ts, name, phone, source)
    sheet_ok, _sheet_err = _forward_to_sheets(ts, name, phone, source)

    # As long as the lead is persisted somewhere (local CSV or the sheet),
    # report success to the visitor.
    if not saved_local and not sheet_ok:
        return jsonify(ok=False, error="could not store lead"), 502

    print(f"[lead] {ts} | {name} | {phone} | {source} "
          f"(local={saved_local}, sheet={sheet_ok})")
    return jsonify(ok=True, stored_local=saved_local, stored_sheet=sheet_ok)


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #
def _print_banner():
    print("=" * 60)
    print("  BMS Smart Home - server")
    print("=" * 60)
    print(f"  Site:    http://{HOST}:{PORT}")
    if SHEETS_WEBHOOK_URL:
        print("  Sheets:  configured (leads forward to Google Sheets)")
    else:
        print("  Sheets:  NOT configured - leads saved to leads.csv only")
        print("           (set SHEETS_WEBHOOK_URL in .env to enable)")
    print("=" * 60)


if __name__ == "__main__":
    _print_banner()
    # threaded=True so a slow Sheets forward doesn't block other requests.
    app.run(host=HOST, port=PORT, threaded=True)
