from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Simple Role-Based Access Control policies
POLICIES = {
    "admin": ["read", "write", "delete"],
    "user": ["read"]
}

class PolicyRequest(BaseModel):
    role: str
    action: str

@app.post("/policy/check")
def check_policy(request: PolicyRequest):
    allowed_actions = POLICIES.get(request.role, [])

    if request.action in allowed_actions:
        return {"allowed": True}

    return {"allowed": False}
