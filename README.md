# Secure Programming — Engku Adlyn Sarah binti Wan Ahmad Shukri (A211766)

TTTN3133 Secure Programming · Case Study 8 — **DeepDetect AI**
Role: API & Crypto Specialist (C9–C10) · Also compiled the SAST report.

This repository holds my part of the group project: **Flaw 5 — Broken JWT
Verification & Hardcoded Secret**, in a vulnerable and a secure version.

> ⚠️ Teaching code. Run on `127.0.0.1` (localhost) only. Never deploy publicly.

## Group
- Aisyah binti Ambo (A211588) — Flaw 2
- Nurul Adriana binti Muzafar (A211023) — Flaw 3 & 6
- Soxsai a/l Sang (A211067) — Flaw 1 & 4
- Engku Adlyn Sarah binti Wan Ahmad Shukri (A211766) — Flaw 5 (this repo)

## Flaw 5 — Broken JWT + Hardcoded Secret (Topic C9/C10 · OWASP A02/A07)
The gateway accepted JWTs signed with `alg:none` and had a hardcoded secret, so an
attacker could forge an admin token without logging in or knowing the secret.
Fix: load the secret from an environment variable and verify the signature with a
pinned algorithm (`algorithms=["HS256"]`), so `none` is rejected.

## Setup
```bash
pip install -r requirements.txt
cd flaw5_jwt
```

## Run & test (before vs after)
```bash
python vulnerable.py        # http://127.0.0.1:5000
```
In a second terminal, forge a token and send it:
```bash
python -c "import jwt;print(jwt.encode({'sub':'attacker','role':'admin'},'',algorithm='none'))"
curl -X POST http://127.0.0.1:5000/api/v1/gateway/whoami -H "Authorization: Bearer <TOKEN>"
# -> {"role":"admin","user":"attacker"}  (the forged token is accepted — the flaw)
```
```bash
# Ctrl+C in terminal 1, then:
python secure.py
```
Send the same token again → **401 Invalid token**. The attack is blocked.

## Files
- `flaw5_jwt/vulnerable.py` — the flaw
- `flaw5_jwt/secure.py` — the fix
