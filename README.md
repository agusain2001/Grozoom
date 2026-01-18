# 🔓 Registration Portal Security Bypass

A Python automation script that bypasses multi-layer security protections on a simulated registration portal to successfully register a user and retrieve the CTF flag.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 Objective

The target is a registration portal secured with experimental anti-bot and anti-replay mechanisms. This script:
- Analyzes and replicates the portal's security handshake
- Dynamically solves cryptographic challenges
- Successfully registers a new user
- Retrieves the hidden flag

## 🚩 Flag Retrieved

```
CTF{Advanced_Python_Automation_Master_2025}
```

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [Security Mechanisms Bypassed](#-security-mechanisms-bypassed)
- [Technical Deep Dive](#-technical-deep-dive)
- [API Flow](#-api-flow)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Disclaimer](#-disclaimer)

---

## ✨ Features

- **Dynamic Execution** - No hardcoded tokens; all values computed at runtime
- **Complete Handshake Replication** - Mimics browser behavior precisely
- **Cryptographic Challenge Solving** - Handles math, sequence, and hash chain proofs
- **AES-256-CBC Encryption** - Proper payload encryption with PKCS7 padding
- **Fingerprint Spoofing** - Generates realistic WebGL and canvas fingerprints
- **Mouse Movement Simulation** - Creates believable interaction patterns
- **Strict Timing Compliance** - Meets the security gateway's timing requirements

---

## 📦 Requirements

- Python 3.8+
- Internet connection to reach the target portal

### Dependencies

| Package | Purpose |
|---------|---------|
| `requests` | HTTP client for API communication |
| `pycryptodome` | AES encryption and cryptographic operations |

---

## 🚀 Installation

### 1. Clone or Download

```bash
# Clone the repository
git clone <repository-url>
cd registration-bypass

# Or simply download solve.py
```

### 2. Install Dependencies

```bash
pip install requests pycryptodome
```

### 3. Verify Installation

```bash
python -c "from Crypto.Cipher import AES; import requests; print('✓ All dependencies installed')"
```

---

## ▶️ Usage

### Basic Execution

```bash
python solve.py
```

### Expected Output

```
============================================================
Registration Portal Bypass Script
============================================================

Target: http://51.195.24.179:8000
Username: testuser_1768545292
Email: testuser_1768545292@example.com

[Step 1] Fetching initial configuration...
  ✓ Received config
  Request Token: 00d6298f
  Session ID: 6832c0f1035baa91
  Math proof calculated: 186

[Step 2] Sending device integrity check...
  ✓ Device check passed
  V Token: e080617247653262
  Sequence proof calculated: 560

[Step 3] Sending security verification...
  ✓ Security verification passed

[Step 4] Validating geographic location...
  Hash proof calculated: 920baedec921608d06f81fc066a929196caa235b...
  ✓ Geographic validation passed
  Final Token: NjgzMmMwZjEwMzViYWE5MQ==

[Step 5] Completing registration...
  Email hash: 02bf032daa517829b5166a96e3e12b7e
  Password hash: 8f9d69e9480bceede29e43c7cac0db43
  Credential proof: 725561f0536d5a93325014ee170106e5

============================================================
🎉 REGISTRATION SUCCESSFUL! 🎉
============================================================

Full Response:
{
  "status": "success",
  "message": "Registration Complete. Welcome to the team.",
  "flag": "CTF{Advanced_Python_Automation_Master_2025}"
}

============================================================
🚩 FLAG: CTF{Advanced_Python_Automation_Master_2025}
============================================================

📝 Message: Registration Complete. Welcome to the team.
```

---

## 🛡️ Security Mechanisms Bypassed

The portal implements a sophisticated 5-layer security architecture:

### 1. Math Challenge
- Server sends three base64-encoded integers: `c1`, `c2`, `c3`
- **Formula:** `(parseInt(atob(c1)) * parseInt(atob(c2)) + parseInt(atob(c3))) % 1000`
- Result must be included in the device check request

### 2. Device Fingerprinting
- WebGL vendor and renderer validation
- Canvas fingerprint verification
- Prevents headless browser detection

### 3. Sequence Challenge
- Server provides an array of base64-encoded numbers
- **Formula:** `parseInt(atob(seq[n-1])) + parseInt(atob(seq[n-2]))`
- Fibonacci-like pattern verification

### 4. Hash Chain Proof
- Server provides a seed string and iteration count
- **Algorithm:** Apply SHA256 repeatedly for N iterations
- Proves computational capability

### 5. Credential Proof
- Complex MD5-based verification chain
- **Formula:** `MD5(email_hash + ":" + password_hash + ":" + salt_hex)`
- Salt: `(9999dfhfdfdhdfsjhdfshjddhfdh5656)` (hex encoded)

### 6. Required Headers
- `Accept-Language` header mandatory
- User-Agent validation
- Origin and Referer checks

---

## 🔬 Technical Deep Dive

### Cryptographic Constants

| Constant | Value | Usage |
|----------|-------|-------|
| AES Key | `CandidateTestKey` | Payload encryption (16 bytes) |
| AES IV | `CandidateTest_IV` | Initialization vector (16 bytes) |
| Salt | `(9999dfhfdfdhdfsjhdfshjddhfdh5656)` | Credential proof hashing |

### Encryption Details

```python
# AES-256-CBC with PKCS7 padding
cipher = AES.new(key, AES.MODE_CBC, iv)
encrypted = cipher.encrypt(pad(plaintext, AES.block_size))
payload = base64.b64encode(encrypted).decode()
```

### Hash Functions Used

| Algorithm | Purpose |
|-----------|---------|
| MD5 | Email hash, password hash, credential proof |
| SHA256 | Hash chain proof computation |

---

## 🔄 API Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    REGISTRATION FLOW                         │
└─────────────────────────────────────────────────────────────┘

     Client                                           Server
        │                                                │
        │  GET /api/v1/init                             │
        │───────────────────────────────────────────────►│
        │  ◄─── challenges, tokens, session_id ─────────│
        │                                                │
        │  POST /api/v1/device_check                    │
        │  (fingerprints + math_proof)                  │
        │───────────────────────────────────────────────►│
        │  ◄─── v_token ────────────────────────────────│
        │                                                │
        │  POST /api/v1/security_verify                 │
        │  (encrypted_payload + seq_proof + v_token)    │
        │───────────────────────────────────────────────►│
        │  ◄─── sec_token ──────────────────────────────│
        │                                                │
        │  POST /api/v1/geo_validate                    │
        │  (location + hash_proof)                      │
        │───────────────────────────────────────────────►│
        │  ◄─── final_token ────────────────────────────│
        │                                                │
        │  POST /api/v1/complete_registration           │
        │  (credentials + proofs + final_token)         │
        │───────────────────────────────────────────────►│
        │  ◄─── success + FLAG ─────────────────────────│
        │                                                │
```

### Endpoint Summary

| Method | Endpoint | Purpose | Returns |
|--------|----------|---------|---------|
| `GET` | `/api/v1/init` | Initialize session | Challenges, tokens |
| `POST` | `/api/v1/device_check` | Validate device | `v_token` |
| `POST` | `/api/v1/security_verify` | Verify security | `sec_token` |
| `POST` | `/api/v1/geo_validate` | Validate location | `final_token` |
| `POST` | `/api/v1/complete_registration` | Register user | Flag |

---

## 📁 Project Structure

```
registration-bypass/
├── solve.py              # Main automation script
├── README.md             # Documentation (this file)
├── success_terminal.png  # Screenshot of successful execution
└── requirements.txt      # Python dependencies (optional)
```

---

## 📸 Screenshots

### Successful Registration

![Success Terminal](success_terminal.png)

---

## 🔧 Troubleshooting

### Common Issues

| Error | Cause | Solution |
|-------|-------|----------|
| `Missing header: accept-language` | Server requires Accept-Language header | Already included in script |
| `ModuleNotFoundError: Crypto` | pycryptodome not installed | `pip install pycryptodome` |
| `Connection refused` | Portal unreachable | Check internet connection |
| `Invalid math proof` | Calculation mismatch | Ensure base64 decoding is correct |

### Debug Mode

To enable verbose logging, modify the script to print intermediate values:

```python
print(f"DEBUG: c1={c1}, c2={c2}, c3={c3}")
print(f"DEBUG: Decoded: a={a}, b={b}, c={c}")
```

---

## ⚠️ Disclaimer

This script was created for **educational purposes** as part of a CTF (Capture The Flag) challenge. It demonstrates:

- Security mechanism analysis
- Cryptographic challenge solving
- API reverse engineering
- Python automation techniques

**Do not use this technique on systems you don't own or have explicit permission to test.**

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- CTF challenge creators for the interesting security puzzle
- Python cryptography community for excellent libraries

---

<p align="center">
  Made with ☕ and 🔐
</p>
