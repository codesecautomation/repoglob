from fastapi import FastAPI

app = FastAPI(title="service_6109")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6109"}
