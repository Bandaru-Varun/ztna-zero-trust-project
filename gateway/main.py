from fastapi import FastAPI, Request, HTTPException
from jose import jwt, JWTError
import requests

app = FastAPI()

# JWT configuration
SECRET_KEY = "ztna-secret-key"
ALGORITHM = "HS256"

# Service URLs
DEVICE_TRUST_URL = "http://localhost:8003/device/check"
POLICY_ENGINE_URL = "http://localhost:8004/policy/check"
INTERNAL_SERVICE_URL = "http://localhost:8005/data"

# Gateway secret for internal service access
GATEWAY_SECRET = "gateway-secret-key"

def verify_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None

@app.get("/secure")
def secure_endpoint(request: Request, action: str = "read"):
    # Authorization header check
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token")

    token = auth_header.split(" ")[1]
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Device trust check
    device_response = requests.get(DEVICE_TRUST_URL, timeout=3)
    device_result = device_response.json()

    if not device_result.get("trusted"):
        raise HTTPException(status_code=403, detail="Untrusted device")

    # Policy engine check
    policy_payload = {
        "role": payload.get("role"),
        "action": action
    }

    policy_response = requests.post(
        POLICY_ENGINE_URL,
        json=policy_payload,
        timeout=3
    )

    policy_result = policy_response.json()

    if not policy_result.get("allowed"):
        raise HTTPException(status_code=403, detail="Policy denied")

    # Internal service access via gateway
    internal_response = requests.get(
        INTERNAL_SERVICE_URL,
        headers={"X-Gateway-Auth": GATEWAY_SECRET},
        timeout=3
    )

    return {
        "message": "Access granted to internal service",
        "user": payload.get("sub"),
        "role": payload.get("role"),
        "internal_data": internal_response.json()
    }
