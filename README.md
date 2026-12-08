Flaw 5 – Broken JWT Authentication
TTTN3133 Secure Programming · Case Study 8 – DeepDetect AI
Prepared by: Aisyah binti Ambo (A211588)
Project Description
This project demonstrates a broken JSON Web Token (JWT) authentication flaw and
its mitigation. It compares a vulnerable gateway that reads a token's claims
without verifying its signature — and so accepts a forged token signed with the
`alg:none` algorithm — with a secure gateway that verifies the signature and
pins the algorithm, rejecting forged tokens. The vulnerable version also stores
the signing secret hardcoded in the source.
Technologies Used
Python 3
Flask (web framework)
PyJWT (JWT library)
Visual Studio Code
Project Structure
```
flaw5-jwt/
├── flaw5_jwt/
│   ├── vulnerable.py     # reads the token WITHOUT verifying the signature
│   └── secure.py         # verifies the signature and pins HS256
├── requirements.txt      # Python dependencies
└── README.md
```
Demonstration
Run the vulnerable gateway and forge an admin token with `alg:none`.
Send the forged token to the vulnerable gateway — it is accepted and returns
`role: admin`, even though the attacker never logged in or knew the secret.
Run the secure gateway and send the same forged token — it is rejected with
`401 Invalid token`.
Compare the results: the vulnerable version trusts the forged token, the
secure version refuses it.
How to run
```bash
pip install -r requirements.txt
cd flaw5_jwt
python vulnerable.py
```
In a second terminal, forge a token and send it:
```bash
python -c "import jwt;print(jwt.encode({'sub':'attacker','role':'admin'},'',algorithm='none'))"
curl -X POST http://127.0.0.1:5000/api/v1/gateway/whoami -H "Authorization: Bearer <TOKEN>"
```
Then stop the vulnerable app (Ctrl+C), run `python secure.py`, and send the same
token again — it now returns 401.
Mitigation
Verify the token's signature and explicitly pin the algorithm
(`jwt.decode(token, secret, algorithms=["HS256"])`), so a token with `alg:none`
is rejected. Load the signing secret from an environment variable instead of
hardcoding it in the source, so it cannot leak through the repository.
Purpose
This demonstration shows why a server must verify a token's signature and control
which algorithms it accepts, and why secrets must never be hardcoded — otherwise
an attacker can impersonate any user, including an administrator, without
credentials.
