# Incident Report — Project 1: Fridge Controller (localhost)

**Lab:** Supermarket Security Lab · **Environment:** isolated VirtualBox lab, localhost only · **Scope:** simulated system, defensive education only.

A deliberately vulnerable simulated supermarket fridge controller, for
learning security in an **isolated lab only**. Never expose it to the
internet or your real network.

1. Entry- I used weak authentication credentials to get into the system.
2. Action - I raised temperature on 3 fridges. 
3. Impact- This type of attack cause financial, reputational damage and it also creates food shortage and most importantly it shows how can keeping an weak security system can cause damages mentioned above.
4. Root Cause- Default credentials (admin;admin) has been used to gain access.  2FA missing, regular monitoring not in place and no authentication on API access found, login attempt not limited. Attacker can forge the security system.
5. Fix- Default credentials should be changed. Regular monitoring should take place via management. 2FA, random session key, authentication on the API.
