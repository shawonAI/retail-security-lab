All systems are simulated and run in an isolated lab, for defensive learning only.

# 🛒 Supermarket Security Lab

> A self-directed DFIR lab: I build a deliberately vulnerable, fictional
> supermarket system, attack it in an isolated environment, then investigate
> and harden it — documenting every step like a real incident responder.

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Focus](https://img.shields.io/badge/focus-DFIR-blue)
![Level](https://img.shields.io/badge/level-student%20project-orange)

I'm an **MSc Cybersecurity student** teaching myself **Digital Forensics &
Incident Response (DFIR)** by doing. This repo is my learning in the open —
each project adds one new skill on top of the last.

> ⚠️ **Scope & ethics:** Everything here is **simulated** and runs in an
> **isolated lab** (VirtualBox, host-only network, no internet exposure).
> This project is for **Defensive education only**.

---

## 💡 Why this exists

In late 2026, attackers raised the temperature of refrigeration systems in
European supermarkets by exploiting internet-exposed controllers protected
only by default passwords — spoiling food and, in places, starting fires. I
rebuilt a simplified version to understand how such attacks work, and more
importantly, **How to detect and prevent them**.

---

## 🧪 Projects

| # | Project | What it demonstrates | Report |
|---|---------|----------------------|--------|
| 1 | Vulnerable fridge controller (localhost) | The build → break → investigate cycle; finding and explaining vulnerabilities | [📄](Project-01/) |
| 2 | Networked attack (Kali → Ubuntu) | Network recon with `nmap`, remote exploitation, **log-based attribution** | [📄](Project-02/) |

*More projects in progress — see the roadmap below.*

---

## 🛠️ Skills demonstrated

- **Reconnaissance** — Host discovery & service enumeration (`nmap`)
- **Exploitation** — Identifying and abusing weaknesses in a controlled lab
- **Incident response** — Timeline reconstruction and incident reporting
- **Root-cause analysis & hardening** — Mapping each fix to a weakness
- **Lab engineering** — Linux, Python/Flask, VirtualBox, isolated networking

---

## 🗺️ Roadmap

- [x] **Project 1** — vulnerable controller (localhost)
- [x] **Project 2** — networked attack
- [ ] **Project 3** — logging & first full investigation
- [ ] **Project 4** — pivoting to a back-end database
- [ ] **Project 5** — credential attacks
- [ ] **Project 6** — disk & memory forensics
- [ ] **Project 7** — blind incident response (capstone)

---

## 👤 About me

MSc Cybersecurity student (University of Hertfordshire) working toward a
career in **DFIR and OSINT**. Building this lab in public to learn by doing.
 — Networked attack: default creds + a controller exposed on the network. [Report](project-02/project2-report.md)
