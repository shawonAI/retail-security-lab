# Project 1 — Vulnerable Fridge Controller (localhost)

The first project in the lab: build a deliberately vulnerable supermarket
fridge controller, attack it on localhost, then investigate and document the
weaknesses.

> ⚠️ Simulated, isolated-lab use only. Never expose it to the internet or a real network.

## Run it

1. Install Python 3.
2. From this folder:
   pip install flask
    python app.py
3. Open http://127.0.0.1:5000 and log in with `admin` / `admin`.
4. Toggle defrost on a fridge and watch its temperature climb toward 50°C —
   the meltdown.

## Weaknesses (each marked `# VULN` in app.py)

- **VULN 1** — hard-coded session secret `changeme` (allows session forgery)
- **VULN 2** — default credentials `admin/admin`
- **VULN 3** — no login rate-limiting (unlimited brute force)
- **VULN 4** — `/api/set` needs no authentication at all

## Findings

See my incident report in this folder for the full write-up.
