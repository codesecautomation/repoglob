from fastapi import FastAPI

app = FastAPI(title="service_6339")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6339"}
