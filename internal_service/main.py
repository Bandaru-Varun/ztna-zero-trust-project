from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

GATEWAY_SECRET = "gateway-secret-key"

@app.get("/data")
def get_data(request: Request):
    gateway_header = request.headers.get("X-Gateway-Auth")

    if gateway_header != GATEWAY_SECRET:
        raise HTTPException(status_code=403, detail="Direct access denied")

    return {
        "data": "Highly sensitive internal data",
        "status": "Accessed via ZTNA Gateway"
    }
