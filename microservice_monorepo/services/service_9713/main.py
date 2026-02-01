from fastapi import FastAPI

app = FastAPI(title="service_9713")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9713"}
