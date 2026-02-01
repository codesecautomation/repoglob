from fastapi import FastAPI

app = FastAPI(title="service_6981")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6981"}
