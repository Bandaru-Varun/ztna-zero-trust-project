from fastapi import FastAPI, Request, HTTPException
from jose import jwt, JWTError

app = FastAPI()

SECRET_KEY = "ztna-secret-key"
ALGORITHM = "HS256"

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

@app.get("/secure")
def secure_endpoint(request: Request):
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        raise HTTPException(status_code=401, detail="Missing token")

    if not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token format")

    token = auth_header.split(" ")[1]
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    return {
        "message": "Access granted via ZTNA Gateway",
        "user": payload.get("sub"),
        "role": payload.get("role")
    }
