from fastapi import FastAPI

app = FastAPI(title="service_9217")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9217"}
