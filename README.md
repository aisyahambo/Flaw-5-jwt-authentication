# Flaw 5 – Broken JWT Authentication

## Case Study 8: DeepDetect AI

## 1. Project Description
This project demonstrates a Broken JWT Authentication vulnerability and its mitigation using Python and Flask.

The project compares two implementations:

* **vulnerable.py** – Reads the token's claims without verifying its signature, which allows a forged `alg:none` token to be accepted. The signing secret is also hardcoded.
* **secure.py** – Verifies the token's signature and pins the algorithm to HS256, rejecting forged tokens. The secret is loaded from an environment variable.

## 2. Technologies Used

* Python
* Flask
* PyJWT
* JWT (JSON Web Token)
* Visual Studio Code

## 3. Project Structure

```
flaw5-jwt/
├── flaw5_jwt/
│   ├── vulnerable.py
│   └── secure.py
├── requirements.txt
└── README.md
```

## 4. Demonstration
The demonstration includes:

1. Forging an admin token signed with the `alg:none` algorithm.
2. Demonstrating authentication bypass using the vulnerable implementation.
3. Testing the same token using the secure implementation.
4. Comparing the results between both implementations.

## 5. Mitigation
Signature verification with a pinned algorithm (`algorithms=["HS256"]`) is used to prevent authentication bypass by treating unsigned tokens as invalid, and the signing secret is loaded from an environment variable instead of being hardcoded.

## 6. Purpose
This project demonstrates the importance of verifying token signatures and controlling accepted algorithms, and of never hardcoding secrets, to protect applications against authentication bypass attacks.
