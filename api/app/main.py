from fastapi import FastAPI

app = FastAPI(title="IoT Edge Pipeline")

@app.get("/")
def read_root():
    return {"message": "IoT Edge API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}
