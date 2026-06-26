#!/usr/bin/env python3
"""
Deploy the BMS Smart Home site to a Raspberry Pi over SSH (paramiko).

Credentials are read from the environment so none are stored in this file:
    PI_HOST   e.g. 192.168.1.192
    PI_USER   e.g. bmswebsite
    PI_PASS   the SSH password

Usage:
    PI_HOST=... PI_USER=... PI_PASS=... python deploy_to_pi.py
"""
import os
import sys
import posixpath

import paramiko

HOST = os.environ["PI_HOST"]
USER = os.environ["PI_USER"]
PW = os.environ["PI_PASS"]

LOCAL_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = f"/home/{USER}/bms-website"

# Only the files the production site actually needs (no venv, backups, junk imgs).
FILES = [
    "index.html", "index-uz.html", "index-en.html",
    "style.css", "script.js", "server.py",
    "robots.txt", "sitemap.xml", "build_i18n.py",
    "requirements.txt", "start.sh", "bms-smarthome.service",
    "README.md", "google-apps-script.gs", ".env.example",
    "images/logo.png", "images/hero-bg.webp", "images/hero-bg.jpg", "images/hero-smart.svg",
    "assets/preview.mp4", "assets/preview-poster.jpg",
]

ENV_CONTENT = "HOST=0.0.0.0\nPORT=8000\nSHEETS_WEBHOOK_URL=\n"

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(HOST, username=USER, password=PW, timeout=25)


def run(cmd, timeout=120, quiet=False):
    _in, out, err = ssh.exec_command(cmd, timeout=timeout)
    o = out.read().decode("utf-8", "replace")
    rc = out.channel.recv_exit_status()
    e = err.read().decode("utf-8", "replace")
    if not quiet:
        tag = "OK " if rc == 0 else f"RC{rc}"
        print(f"[{tag}] {cmd}")
        body = (o + e).strip()
        if body:
            for line in body.splitlines()[-12:]:
                print("       " + line)
    return rc, o, e


def sudo(cmd, timeout=300):
    # -S reads the password from stdin; -p '' suppresses the prompt text.
    return run(f"echo '{PW}' | sudo -S -p '' bash -c \"{cmd}\"", timeout=timeout)


print("=== 1/6  Preparing directories ===")
run(f"mkdir -p {APP_DIR}/images {APP_DIR}/assets")

print("\n=== 2/6  Uploading files ===")
sftp = ssh.open_sftp()
for rel in FILES:
    local = os.path.join(LOCAL_DIR, rel.replace("/", os.sep))
    remote = posixpath.join(APP_DIR, rel)
    if not os.path.isfile(local):
        print(f"   ! missing locally, skipped: {rel}")
        continue
    sftp.put(local, remote)
    size = os.path.getsize(local)
    print(f"   ↑ {rel}  ({size:,} bytes)")

# Write .env fresh (do not overwrite an existing one that may hold the Sheets URL)
try:
    sftp.stat(posixpath.join(APP_DIR, ".env"))
    print("   = .env already exists on Pi — left as-is")
except IOError:
    with sftp.open(posixpath.join(APP_DIR, ".env"), "w") as fh:
        fh.write(ENV_CONTENT)
    print("   ↑ .env (created)")
sftp.close()

print("\n=== 3/6  Normalising start.sh line endings ===")
run(f"sed -i 's/\\r$//' {APP_DIR}/start.sh && chmod +x {APP_DIR}/start.sh")

print("\n=== 4/6  Python venv + dependencies ===")
rc, _, _ = run(f"test -x {APP_DIR}/.venv/bin/python && echo exists", quiet=True)
run(f"cd {APP_DIR} && python3 -m venv .venv", timeout=120)
run(f"cd {APP_DIR} && ./.venv/bin/pip install --upgrade pip", timeout=180)
rc, o, e = run(f"cd {APP_DIR} && ./.venv/bin/pip install -r requirements.txt", timeout=300)
if rc != 0:
    print("!! pip install failed — aborting before service setup."); sys.exit(1)

print("\n=== 5/6  systemd service (autostart) ===")
sudo(f"cp {APP_DIR}/bms-smarthome.service /etc/systemd/system/bms-smarthome.service")
sudo("systemctl daemon-reload")
sudo("systemctl enable bms-smarthome")
sudo("systemctl restart bms-smarthome")

print("\n=== 6/6  Verify ===")
run("sleep 2 && systemctl is-active bms-smarthome")
run("systemctl --no-pager --lines=8 status bms-smarthome | cat", quiet=False)
run("curl -s -o /dev/null -w 'HTTP %{http_code}\\n' http://localhost:8000/")
run("curl -s http://localhost:8000/ | grep -o '<title>[^<]*</title>' | head -1")

ssh.close()
print("\nDEPLOY DONE")
