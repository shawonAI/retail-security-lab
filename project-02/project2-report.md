# Incident Report — Networked Fridge Controller Attack (Lab)

**Project:** Supermarket Security Lab — Project 2
**Author:** Shawon
**Date:** 2026-12-23
**Environment:** Isolated VirtualBox Host-Only lab (no internet exposure). All systems simulated. For defensive education only.

---

## Summary

A simulated supermarket refrigeration controller was deployed on a Linux
server and attacked from a separate machine across an isolated network.
Using default credentials and an unnecessarily network-exposed service, the
attacker gained access and forced a fridge into defrost, driving its
temperature toward 50°C — the same failure mode seen in the real 2026
European supermarket attacks. This report documents how the target was
found, how access was gained, the root causes, and the fixes.

## Environment

| Role     | Host       | IP              |
|----------|------------|-----------------|
| Attacker | Kali Linux | 192.168.56.20   |
| Target   | Ubuntu Server (`frostbyte`) | 192.168.56.10 |

The controller ran a Python/Flask web app on port 5000, bound to `0.0.0.0`.

## Timeline / What happened

1. Confirmed the target was reachable from the attacker: `ping 192.168.56.10` → 0% packet loss.
2. **Host discovery:** `nmap -sn 192.168.56.0/24` — identified the live target at 192.168.56.10.
3. **Port/service scan:** `nmap -sV 192.168.56.10` — found:
   - **22/tcp** — SSH (OpenSSH)
   - **5000/tcp** — HTTP, **Werkzeug (Python)** — i.e. a Flask web app
4. **Access:** logged into the web app with default credentials **`admin` / `admin`**.
5. **Impact action:** toggled a fridge into defrost; its temperature climbed toward 50°C.
6. Every request was logged on the controller with the **attacker's source IP (192.168.56.20)** and a timestamp.

## How access was gained

The login form accepted the default credentials `admin/admin`. A second,
worse path also existed: the `/api/set` endpoint required **no
authentication at all**, so a fridge could be controlled with a single
request and no login.

## Impact

- Spoiled stock and food-safety risk (temperature forced toward 50°C).
- In a real chain: financial loss, reputational damage, and disruption.

## Root cause — weaknesses found

1. **Default credentials** (`admin/admin`).
2. **Network over-exposure** — the controller was bound to `0.0.0.0`,
   meaning it listened on every interface and was reachable by any machine
   on the network. A refrigeration controller should not be reachable from
   a general workstation like the attacker's at all.
3. **Unauthenticated control API** (`/api/set` needs no login).
4. **Weak, hard-coded session key** (allows session forgery).
5. **No login rate-limiting** (unlimited password guessing).
6. **No monitoring/alerting** to detect the attack as it happened.

## Fixes / recommendations

- **Credentials:** remove default accounts; enforce strong, unique passwords.
- **Network (key fix for this incident):** do not expose the controller to
  the general network. Bind to localhost or a management interface only,
  place it on an isolated/segmented network (VLAN), and firewall port 5000.
  Require VPN for remote maintenance instead of direct exposure.
- **API:** require authentication on all control endpoints.
- **Sessions:** use a strong, random secret key.
- **Brute force:** add rate-limiting / lockout on the login.
- **Detection:** centralise logs and alert on suspicious activity (e.g. a
  new source IP changing fridge settings).

## DFIR lesson

Because this was a network attack, the controller's logs recorded the
**attacker's source IP (192.168.56.20)** — attribution that was impossible
in the localhost-only Project 1. Logs tie actions to a source, which is how
responders scope an incident. Equally important: **investigate from the
evidence, not from memory** — every fact above was confirmed from nmap
output and the server logs, not recalled.
