All systems are simulated and run in an isolated lab, for defensive learning only.


# FridgeCtrl Lab (Phase 2 starter)

A deliberately vulnerable simulated supermarket fridge controller, for
learning security in an **isolated lab only**. Never expose it to the
internet or your real network.

## Run it

1. Install Python 3 if you don't have it.
2. In a terminal, from this folder:

   ```
   pip install flask
   python app.py
   ```

3. Open http://127.0.0.1:5000 in your browser.
4. Log in with `admin` / `admin`.
5. You'll see three fridges. Click "toggle defrost" on one and watch
   its current temperature climb toward 50C over the next ~minute.
   That's the meltdown.

## The planted weaknesses (what you'll attack, then fix)

- **VULN 1** — hard-coded session secret `changeme`
- **VULN 2** — default credentials `admin/admin`
- **VULN 3** — no rate limiting on login (unlimited brute force)
- **VULN 4** — `/api/set` needs no login at all

Each is marked with a `# VULN` comment in `app.py`.

## Next phases
- Phase 4: attack it (find it, brute force, flip defrost via the open API)
- Phase 5: harden it (fix each VULN)
- Phase 6: re-attack and write up the before/after


- Project 2
 — Networked attack: default creds + a controller exposed on the network. [Report](project-02/project2-report.md)
