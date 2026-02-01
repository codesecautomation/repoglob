from fastapi import FastAPI

app = FastAPI(title="service_5666")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5666"}
