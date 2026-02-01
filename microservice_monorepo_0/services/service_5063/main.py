from fastapi import FastAPI

app = FastAPI(title="service_5063")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5063"}
