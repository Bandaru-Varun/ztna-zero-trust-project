from fastapi import FastAPI

app = FastAPI()

@app.get("/device/check")
def check_device():
    return {"trusted": False}
