# Project 1 — The Vulnerable Fridge Controller

**Lab series:** Supermarket Security Lab
**Level:** Beginner
**Runs on:** your own PC (localhost — no VM needed)
**Time:** about 1–2 hours

---

## Objective

Run one deliberately vulnerable supermarket fridge controller, attack it,
and write your first short incident report. This is the whole
**build → break → investigate** loop at its smallest, so the rest of the
series feels familiar.

## What you need

- A PC (Windows, macOS, or Linux)
- The file **`app.py`** (provided separately)
- A web browser
- Python 3 and Flask — installed in Part 0 below

---

## Part 0 — Install the tools

Do this once. If you already have Python 3, skip to the "Check it" step.

### Windows
1. Go to **https://www.python.org/downloads/** and download the latest
   Python 3 installer.
2. Run the installer. **Tick "Add python.exe to PATH"** at the bottom of
   the first screen (important), then click "Install Now".
3. Open a terminal: press the Windows key, type **cmd**, press Enter.

### macOS
1. Open **Terminal** (Cmd+Space, type "Terminal").
2. The easiest route is Homebrew. If you don't have it, paste the install
   command from **https://brew.sh** and run it.
3. Then install Python: `brew install python`

### Linux (Ubuntu/Debian/Kali)
1. Open a terminal.
2. Run: `sudo apt update && sudo apt install -y python3 python3-pip`

### Check it (all systems)
Run these two commands. Both should print a version number, not an error:

```
python3 --version
pip3 --version
```

> On Windows, if `python3` isn't found, use `python` and `pip` instead
> (without the 3) for every command in this file.

### Install Flask (the one library this project needs)

```
pip install flask
```

If Linux refuses with an "externally-managed-environment" message, use:

```
pip install flask --break-system-packages
```

That's everything installed. You won't need to repeat Part 0 for later
projects on the same machine.

---

## Part A — Build (get it running)

1. Open a terminal.
2. Move into the folder that has `app.py` (use `cd path/to/folder`).
3. Start it: `python3 app.py`  (or `python app.py` on Windows)
4. Open **http://127.0.0.1:5000** in your browser.

You should see a plain "FridgeCtrl login" page. If so, the build works.

> Note: the app is bound to `127.0.0.1`, so only your own PC can reach it.
> That is your containment for this project. Leave it that way.

## Part B — Break (attack it)

5. Log in with username **`admin`** and password **`admin`**.
   (You just used your first weakness: default credentials.)
6. On the dashboard, find a fridge and click **"toggle defrost"**.
7. Keep the page open for about a minute and refresh. Watch that fridge's
   **current temperature climb toward 50°C** while the others stay normal.

That is the meltdown — the same effect as the real 2026 French supermarket
attack, where fridges were pushed into defrost overnight and food spoiled.

**Optional bonus attack:** there is a hidden API that needs *no login at
all*. If you're comfortable with the terminal, try:

```
curl -X POST http://127.0.0.1:5000/api/set \
  -H "Content-Type: application/json" \
  -d '{"unit":"aisle-3-meat","defrost":true}'
```

If that cooks the meat fridge without you logging in, you've found a second,
worse weakness.

## Part C — Investigate (your first report)

Now switch hats. You are the responder arriving after the incident. Create a
file called **`project1-report.md`** and answer these in your own words:

1. **Entry** — how did the "attacker" get in?
2. **Action** — what did they change, and how?
3. **Impact** — what was the real-world damage? (spoiled stock, safety risk)
4. **Root cause** — which weaknesses made it possible? Open `app.py` and
   look for the `# VULN` comments; there are **four** planted weaknesses.
5. **Fix** — one sentence each on how you'd stop each weakness.

Keep it short. Clear and honest beats long and polished.

---

## Part D — Publish (optional but recommended)

See **PUBLISHING-KIT.md** for full steps. In short:
- Push `app.py` + your report to a GitHub repo (your portfolio).
- Write a short ডিজিটাল দারোয়ান post: the real fridge attack, the
  default-password lesson, and a link to the repo.

Framing: defensive, educational, on your own simulated system.

## Deliverable

- [ ] `project1-report.md` written
- [ ] (optional) pushed to GitHub
- [ ] (optional) ডিজিটাল দারোয়ান post published

## Done when

You can explain, in plain English, how a **default password** led to a
freezer full of spoiled meat.

---

## New this project

The complete build → break → investigate loop, kept deliberately tiny.

## What's next — Project 2

Move this controller onto its own **Ubuntu Server VM**, put it on a
Host-Only network with your Kali VM, and attack it **across the network**
instead of on localhost. You'll learn network recon with `nmap`.
Ask for the Project 2 lab file when your report here is done.
