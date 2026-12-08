"""
Flaw 5 — Broken JWT Verification & Hardcoded Secret — SECURE
Case Study 8 · Topic C9/C10 · OWASP A02/A07
Run:  python secure.py   ->  http://127.0.0.1:5000  (localhost only)
  (set a secret first, else a random one is generated)
  export JWT_SECRET="your-long-random-secret"

A forged alg=none token now returns 401.
"""
import os
import secrets
import jwt
from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# FIX: secret from the environment, never hardcoded.
JWT_SECRET = os.environ.get("JWT_SECRET") or secrets.token_hex(32)
JWT_ALG = "HS256"


@app.route("/api/v1/gateway/whoami", methods=["POST"])
def whoami():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ").strip()
    try:
        # FIX: verify the signature AND pin the algorithm — 'none' is rejected.
        claims = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
    except jwt.InvalidTokenError:
        abort(401, "Invalid token")
    return jsonify(user=claims.get("sub"), role=claims.get("role"))


@app.route("/make-demo-token")
def make_demo_token():
    """Helper: a VALID token so you can show the secure path also accepts good tokens."""
    tok = jwt.encode({"sub": "alice", "role": "analyst"}, JWT_SECRET, algorithm=JWT_ALG)
    return tok


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
