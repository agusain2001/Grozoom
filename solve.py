"""
Registration Portal Bypass Script
This script automates the registration process on the secured portal
by replicating the multi-step handshake and cryptographic challenges.

Author: Automated Security Analysis
"""

import requests
import base64
import hashlib
import json
import time
import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# Configuration
BASE_URL = "http://51.195.24.179:8000"
AES_KEY = b"CandidateTestKey"  # 16 bytes
AES_IV = b"CandidateTest_IV"   # 16 bytes
# Salt is stored as a CryptoJS WordArray and .toString() returns hex by default
SALT_UTF8 = "(9999dfhfdfdhdfsjhdfshjddhfdh5656)"  
SALT_HEX = SALT_UTF8.encode('utf-8').hex()  # 283939393964666866646664686466736a68646673686a6464686664683536353629

# User credentials for registration - randomize to avoid conflicts
USERNAME = "testuser_" + str(int(time.time()))
EMAIL = f"{USERNAME}@example.com"
PASSWORD = "SecureP@ss123!"


def md5_hash(data: str) -> str:
    """Calculate MD5 hash of a string."""
    return hashlib.md5(data.encode()).hexdigest()


def sha256_hash(data: str) -> str:
    """Calculate SHA256 hash of a string."""
    return hashlib.sha256(data.encode()).hexdigest()


def aes_encrypt(plaintext: str) -> str:
    """Encrypt data using AES-CBC with PKCS7 padding."""
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    padded_data = pad(plaintext.encode(), AES.block_size)
    encrypted = cipher.encrypt(padded_data)
    return base64.b64encode(encrypted).decode()


def decode_base64_int(b64_str: str) -> int:
    """Decode a base64 string to an integer."""
    decoded = base64.b64decode(b64_str).decode()
    return int(decoded)


def calculate_math_proof(c1: str, c2: str, c3: str) -> int:
    """Calculate math proof: (parseInt(atob(c1)) * parseInt(atob(c2)) + parseInt(atob(c3))) % 1000"""
    a = decode_base64_int(c1)
    b = decode_base64_int(c2)
    c = decode_base64_int(c3)
    result = (a * b + c) % 1000
    return result


def calculate_sequence_proof(seq: list) -> int:
    """Calculate sequence proof: parseInt(atob(seq[last])) + parseInt(atob(seq[second-to-last]))"""
    # seq is a list of base64-encoded integers
    n = len(seq)
    last = decode_base64_int(seq[n - 1])
    second_last = decode_base64_int(seq[n - 2])
    return last + second_last


def calculate_hash_chain(seed: str, iterations: int) -> str:
    """Calculate hash chain by repeatedly applying SHA256."""
    result = seed
    for _ in range(iterations):
        result = sha256_hash(result)
    return result


def calculate_credential_proof(email: str, password: str) -> str:
    """
    Calculate credential proof using MD5 hashing.
    Formula: MD5(email_hash + ":" + password_hash + ":" + salt_hex)
    where salt_hex is the hex encoding of the UTF-8 salt string
    """
    email_hash = md5_hash(email)
    password_hash = md5_hash(password)
    # The salt is converted using .toString() which defaults to hex in CryptoJS
    combined = f"{email_hash}:{password_hash}:{SALT_HEX}"
    return md5_hash(combined)


def generate_canvas_fingerprint() -> str:
    """Generate a fake canvas fingerprint data URL."""
    random_data = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/', k=200))
    return f"data:image/png;base64,{random_data}"


def generate_mouse_movements() -> list:
    """Generate fake mouse movement data."""
    movements = []
    x, y = random.randint(100, 300), random.randint(100, 300)
    t = int(time.time() * 1000)
    for i in range(10):
        x += random.randint(5, 50)
        y += random.randint(5, 50)
        t += random.randint(50, 200)
        movements.append({"x": x, "y": y, "t": t})
    return movements


def main():
    print("=" * 60)
    print("Registration Portal Bypass Script")
    print("=" * 60)
    print(f"\nTarget: {BASE_URL}")
    print(f"Username: {USERNAME}")
    print(f"Email: {EMAIL}")
    
    session = requests.Session()
    
    # Add common headers - including Accept-Language which is required
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Accept-Language": "en-US,en;q=0.9",
        "Origin": BASE_URL,
        "Referer": f"{BASE_URL}/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    session.headers.update(headers)
    
    # ============================================================
    # Step 1: GET /api/v1/init - Fetch initial configuration
    # ============================================================
    print("\n[Step 1] Fetching initial configuration...")
    try:
        response = session.get(f"{BASE_URL}/api/v1/init")
        response.raise_for_status()
        config = response.json()
        print(f"  ✓ Received config")
        
        # Extract challenges and tokens
        request_token = config.get("request_token", "")
        session_id = config.get("session_id", "")
        c1 = config.get("c1", "")
        c2 = config.get("c2", "")
        c3 = config.get("c3", "")
        seq = config.get("seq", [])
        hc_s = config.get("hc_s", "")  # hash chain seed
        hc_i = config.get("hc_i", 10)   # hash chain iterations
        
        print(f"  Request Token: {request_token[:40]}..." if len(request_token) > 40 else f"  Request Token: {request_token}")
        print(f"  Session ID: {session_id[:40]}..." if len(session_id) > 40 else f"  Session ID: {session_id}")
    except Exception as e:
        print(f"  ✗ Error: {e}")
        if 'response' in dir() and hasattr(response, 'text'):
            print(f"  Response: {response.text}")
        return
    
    # Calculate math proof
    math_proof = calculate_math_proof(c1, c2, c3)
    print(f"  Math proof calculated: {math_proof}")
    
    # ============================================================
    # Step 2: POST /api/v1/device_check - Device integrity check
    # ============================================================
    print("\n[Step 2] Sending device integrity check...")
    device_payload = {
        "webgl_vendor": "Google Inc. (NVIDIA)",
        "webgl_renderer": "ANGLE (NVIDIA, NVIDIA GeForce GTX 1080 Direct3D11 vs_5_0 ps_5_0, D3D11)",
        "request_token": request_token,
        "math_proof": math_proof,
        "canvas_fingerprint": generate_canvas_fingerprint()
    }
    try:
        response = session.post(f"{BASE_URL}/api/v1/device_check", json=device_payload)
        response.raise_for_status()
        device_result = response.json()
        print(f"  ✓ Device check passed")
        v_token = device_result.get("v_token", "")
        print(f"  V Token: {v_token[:40]}..." if len(v_token) > 40 else f"  V Token: {v_token}")
    except Exception as e:
        print(f"  ✗ Error: {e}")
        if 'response' in dir() and hasattr(response, 'text'):
            print(f"  Response: {response.text}")
        return
    
    # Calculate sequence proof
    seq_proof = calculate_sequence_proof(seq)
    print(f"  Sequence proof calculated: {seq_proof}")
    
    # ============================================================
    # Step 3: POST /api/v1/security_verify - Security verification
    # ============================================================
    print("\n[Step 3] Sending security verification...")
    
    # Create encrypted payload
    security_data = {
        "timestamp": int(time.time() * 1000),
        "user_hash": md5_hash(USERNAME),
        "nonce": random.randint(100000, 999999),
        "session": session_id
    }
    encrypted_payload = aes_encrypt(json.dumps(security_data))
    
    security_payload = {
        "payload": encrypted_payload,
        "seq_proof": seq_proof,
        "v_token": v_token
    }
    try:
        response = session.post(f"{BASE_URL}/api/v1/security_verify", json=security_payload)
        response.raise_for_status()
        security_result = response.json()
        print(f"  ✓ Security verification passed")
        sec_token = security_result.get("sec_token", security_result.get("token", ""))
    except Exception as e:
        print(f"  ✗ Error: {e}")
        if 'response' in dir() and hasattr(response, 'text'):
            print(f"  Response: {response.text}")
        return
    
    # ============================================================
    # Step 4: POST /api/v1/geo_validate - Geographic validation
    # ============================================================
    print("\n[Step 4] Validating geographic location...")
    hash_proof = calculate_hash_chain(hc_s, hc_i)
    print(f"  Hash proof calculated: {hash_proof[:40]}...")
    
    geo_payload = {
        "country": "IN",
        "timezone": "Asia/Calcutta",
        "currency": "INR",
        "hash_proof": hash_proof
    }
    try:
        response = session.post(f"{BASE_URL}/api/v1/geo_validate", json=geo_payload)
        response.raise_for_status()
        geo_result = response.json()
        print(f"  ✓ Geographic validation passed")
        final_token = geo_result.get("final_token", "")
        print(f"  Final Token: {final_token[:40]}..." if len(final_token) > 40 else f"  Final Token: {final_token}")
    except Exception as e:
        print(f"  ✗ Error: {e}")
        if 'response' in dir() and hasattr(response, 'text'):
            print(f"  Response: {response.text}")
        return
    
    # ============================================================
    # Step 5: POST /api/v1/complete_registration - Final registration
    # ============================================================
    print("\n[Step 5] Completing registration...")
    
    email_hash = md5_hash(EMAIL)
    password_hash = md5_hash(PASSWORD)
    credential_proof = calculate_credential_proof(EMAIL, PASSWORD)
    mouse_data = generate_mouse_movements()
    
    print(f"  Email hash: {email_hash}")
    print(f"  Password hash: {password_hash}")
    print(f"  Credential proof: {credential_proof}")
    
    registration_payload = {
        "username": USERNAME,
        "email": EMAIL,
        "password": PASSWORD,
        "email_hash": email_hash,
        "password_hash": password_hash,
        "credential_proof": credential_proof,
        "final_token": final_token,
        "mouse_data": mouse_data
    }
    try:
        response = session.post(f"{BASE_URL}/api/v1/complete_registration", json=registration_payload)
        response.raise_for_status()
        result = response.json()
        
        print(f"\n{'=' * 60}")
        print("🎉 REGISTRATION SUCCESSFUL! 🎉")
        print("=" * 60)
        print(f"\nFull Response:")
        print(json.dumps(result, indent=2))
        
        # Look for the flag
        if "flag" in result:
            print(f"\n{'=' * 60}")
            print(f"🚩 FLAG: {result['flag']}")
            print("=" * 60)
        if "message" in result:
            print(f"\n📝 Message: {result['message']}")
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        if 'response' in dir() and hasattr(response, 'text'):
            print(f"  Response: {response.text}")
        return


if __name__ == "__main__":
    main()
    