"""
Flaw 5 — Broken JWT Verification & Hardcoded Secret — VULNERABLE
Case Study 8 · Topic C9/C10 · OWASP A02/A07
Run:  python vulnerable.py   ->  http://127.0.0.1:5000  (localhost only)

Demo: POST /api/v1/gateway/whoami with a token signed alg=none and
role=admin — the server trusts it.
"""
import jwt
from flask import Flask, request, jsonify

app = Flask(__name__)

# VULNERABLE: secret hardcoded in source (also leaks if the repo is read).
JWT_SECRET = "deepdetect_secret_key_2026"


@app.route("/api/v1/gateway/whoami", methods=["POST"])
def whoami():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    # VULNERABLE: signature not verified, so an alg=none token is accepted.
    claims = jwt.decode(token, options={"verify_signature": False})
    return jsonify(user=claims.get("sub"), role=claims.get("role"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
