from fastapi import FastAPI

app = FastAPI(title="service_9286")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9286"}
