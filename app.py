"""
FridgeCtrl Lab — a DELIBERATELY VULNERABLE simulated supermarket
refrigeration controller, for security learning in an isolated lab ONLY.

Do NOT put this on the public internet. Run it on localhost or a
host-only VM network. Every weakness in here is intentional and is
documented with a  # VULN  comment so you know what you'll be fixing
in the harden phase.
"""

import threading
import time
from flask import Flask, request, redirect, session, jsonify, render_template_string

app = Flask(__name__)
# VULN 1: hard-coded, guessable secret key (session cookies can be forged)
app.secret_key = "changeme"

# VULN 2: default credentials, like the real controllers left online
USERS = {"admin": "admin"}

# ---- The simulated fridges ----------------------------------------------
# Each fridge has a target temperature (setpoint) and a current temperature
# that drifts toward the setpoint. "defrost" mode shoves it up toward +50C,
# exactly like the real attack.
fridges = {
    "aisle-1-dairy":   {"setpoint": 4.0,  "current": 4.0,  "defrost": False},
    "aisle-2-frozen":  {"setpoint": -18.0, "current": -18.0, "defrost": False},
    "aisle-3-meat":    {"setpoint": 2.0,  "current": 2.0,  "defrost": False},
}
lock = threading.Lock()


def physics_loop():
    """Background thread: nudge each fridge's temperature every second."""
    while True:
        with lock:
            for f in fridges.values():
                target = 50.0 if f["defrost"] else f["setpoint"]
                # move 5% of the remaining gap each tick
                f["current"] += (target - f["current"]) * 0.05
        time.sleep(1)


threading.Thread(target=physics_loop, daemon=True).start()

# ---- Pages ---------------------------------------------------------------
LOGIN = """
<h2>FridgeCtrl login</h2>
<form method="post">
  user: <input name="user"><br>
  pass: <input name="pass" type="password"><br>
  <button>log in</button>
</form>{{msg}}
"""

DASH = """
<h2>FridgeCtrl dashboard</h2>
<table border=1 cellpadding=6>
<tr><th>unit</th><th>setpoint</th><th>current</th><th>defrost</th><th></th></tr>
{% for name, f in fridges.items() %}
<tr>
  <td>{{name}}</td><td>{{"%.1f"|format(f.setpoint)}}C</td>
  <td>{{"%.1f"|format(f.current)}}C</td>
  <td>{{"ON" if f.defrost else "off"}}</td>
  <td><a href="/toggle/{{name}}">toggle defrost</a></td>
</tr>
{% endfor %}
</table>
<p><a href="/logout">log out</a></p>
"""


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u, p = request.form.get("user"), request.form.get("pass")
        # VULN 3: no rate limiting, so brute force is unlimited
        if USERS.get(u) == p:
            session["user"] = u
            return redirect("/dash")
        return render_template_string(LOGIN, msg="<p>wrong</p>")
    return render_template_string(LOGIN, msg="")


@app.route("/dash")
def dash():
    if "user" not in session:
        return redirect("/")
    return render_template_string(DASH, fridges=fridges)


@app.route("/toggle/<name>")
def toggle(name):
    if "user" not in session:
        return redirect("/")
    with lock:
        if name in fridges:
            fridges[name]["defrost"] = not fridges[name]["defrost"]
    return redirect("/dash")


# VULN 4: this API needs NO login at all — anyone who finds it can cook a fridge
@app.route("/api/set", methods=["POST"])
def api_set():
    data = request.get_json(force=True)
    name = data.get("unit")
    with lock:
        if name in fridges:
            if "setpoint" in data:
                fridges[name]["setpoint"] = float(data["setpoint"])
            if "defrost" in data:
                fridges[name]["defrost"] = bool(data["defrost"])
            return jsonify(fridges[name])
    return jsonify({"error": "no such unit"}), 404


@app.route("/api/status")
def api_status():
    return jsonify(fridges)


if __name__ == "__main__":
    # bound to localhost only — keep it that way in the lab
    app.run(host="127.0.0.1", port=5000, debug=False)
