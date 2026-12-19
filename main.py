from fastapi import FastAPI

app = FastAPI(title="D-Remote")

@app.get("/")
def home():
    return {
        "app": "D-Remote",
        "status": "online",
        "message": "Server berhasil berjalan"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
