from fastapi import FastAPI

app = FastAPI(title="service_6454")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6454"}
