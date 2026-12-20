# Publishing Kit — GitHub + Facebook

Use this at the end of every project. Publishing turns your lab work into a
portfolio (GitHub) and public reach (your ডিজিটাল দারোয়ান page).

**Framing rule:** always present this as defensive, educational work on your
OWN simulated system. Focus on awareness and how to fix the weakness, never
on attacking real-world systems. This keeps you safe and professional.

---

## Part 1 — GitHub (your portfolio)

### One-time setup
1. Make a free account at https://github.com if you don't have one.
2. Install git: `sudo apt install git` (Linux) or https://git-scm.com (Windows/Mac).

### Suggested repo layout
One repo for the whole series, a folder per project:

```
supermarket-security-lab/
├── README.md                     <- overview (template below)
├── project-01-fridge-controller/
│   ├── app.py
│   ├── lab-sheet.md
│   └── report.md                 <- your incident report
├── project-02-network-attack/
└── ...
```

### Push a project (run inside the repo folder)
```
git init
git add .
git commit -m "Project 1: vulnerable fridge controller + incident report"
git branch -M main
git remote add origin https://github.com/<your-username>/supermarket-security-lab.git
git push -u origin main
```
(Create the empty repo on github.com first, then copy its URL into the
`git remote add` line. After the first push, later projects just need
`git add . && git commit -m "..." && git push`.)

### Repo README template
```
# Supermarket Security Lab

A self-directed DFIR learning lab: I build a deliberately vulnerable
fictional supermarket system, attack it in an isolated environment, then
investigate and harden it — documenting each incident like a real responder.

> All systems here are simulated and run in an isolated lab. This project is
> for defensive education only.

## Projects
- **Project 1 — Fridge controller:** default-credential and exposed-API
  weaknesses in a simulated refrigeration controller. [Report](project-01-fridge-controller/report.md)
- _(more as I complete them)_

## Skills shown
Incident reporting · log/timeline analysis · network recon · hardening
```

---

## Part 2 — Facebook (ডিজিটাল দারোয়ান)

A short post per project. Keep it simple for a general audience: a real-world
hook, what you tested, ONE safety lesson, and the GitHub link.

### Post template (English — I can write the Bangla version per project)
```
🧊 How a supermarket fridge can be "hacked" — and what it teaches us

Recently, hackers in Europe raised supermarket fridge temperatures remotely,
spoiling food. I rebuilt a simple version of that system in my own lab to
understand how.

The cause was basic: an internet-connected controller left with a default
password (admin/admin).

The lesson for everyone: change default passwords on ANY smart device —
cameras, routers, fridges. It's the single easiest security win.

🔧 Full write-up + code: <your GitHub link>

#CyberSecurity #DFIR #ডিজিটাল_দারোয়ান
```

### Tips
- Lead with the real-world event; it makes people care.
- One lesson per post, aimed at ordinary people, not experts.
- Always link the GitHub repo so technical viewers can go deeper.
- A 30–60 second screen-recording of the fridge hitting 50°C makes a great
  video post for the page.
