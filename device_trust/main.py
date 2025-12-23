from fastapi import FastAPI, Request

app = FastAPI()

# PRODUCTION MODE:
# Device trust is enforced using device fingerprinting.
# For demo/testing, specific device fingerprints can be whitelisted.

TRUSTED_DEVICES = {
    "trusted-device-123",
    "trusted-device-456",
    "curl/7.81.0-127.0.0.1"   # Demo device fingerprint
}

def generate_device_fingerprint(request: Request):
    user_agent = request.headers.get("User-Agent", "unknown")
    ip_address = request.client.host
    return f"{user_agent}-{ip_address}"

@app.get("/device/check")
def check_device(request: Request):
    fingerprint = generate_device_fingerprint(request)

    if fingerprint in TRUSTED_DEVICES:
        return {"trusted": True}

    return {
        "trusted": False,
        "fingerprint": fingerprint
    }
