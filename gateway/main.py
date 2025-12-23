from fastapi import FastAPI, Request, HTTPException
from jose import jwt, JWTError
import requests

app = FastAPI()

SECRET_KEY = "ztna-secret-key"
ALGORITHM = "HS256"
DEVICE_TRUST_URL = "http://localhost:8003/device/check"

def verify_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None

@app.get("/secure")
def secure_endpoint(request: Request):
    print("Secure endpoint called")

    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        print("No authorization token provided")
        raise HTTPException(status_code=401, detail="Invalid token")

    token = auth_header.split(" ")[1]
    payload = verify_token(token)

    if not payload:
        print("Token verification failed")
        raise HTTPException(status_code=401, detail="Invalid token")

    print("Token valid, calling device trust service")

    response = requests.get(DEVICE_TRUST_URL, timeout=3)
    trust_result = response.json()
    print("Device trust response:", trust_result)

    if not trust_result.get("trusted"):
        print("Device not trusted, access denied")
        raise HTTPException(status_code=403, detail="Untrusted device")

    print("Device trusted, access granted")

    return {
        "message": "Access granted via ZTNA Gateway",
        "user": payload.get("sub")
    }
from fastapi import FastAPI, Request, HTTPException
from jose import jwt, JWTError
import requests

app = FastAPI()

SECRET_KEY = "ztna-secret-key"
ALGORITHM = "HS256"
DEVICE_TRUST_URL = "http://localhost:8003/device/check"

def verify_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None

@app.get("/secure")
def secure_endpoint(request: Request):
    print("Secure endpoint called")

    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        print("No authorization token provided")
        raise HTTPException(status_code=401, detail="Invalid token")

    token = auth_header.split(" ")[1]
    payload = verify_token(token)

    if not payload:
        print("Token verification failed")
        raise HTTPException(status_code=401, detail="Invalid token")

    print("Token valid, calling device trust service")

    response = requests.get(DEVICE_TRUST_URL, timeout=3)
    trust_result = response.json()
    print("Device trust response:", trust_result)

    if not trust_result.get("trusted"):
        print("Device not trusted, access denied")
        raise HTTPException(status_code=403, detail="Untrusted device")

    print("Device trusted, access granted")

    return {
        "message": "Access granted via ZTNA Gateway",
        "user": payload.get("sub")
    }
