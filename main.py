from fastapi import FastAPI

app = FastAPI(title="FastAPI on EC2")

@app.get("/")
def health():
    return {"status": "ok"}
