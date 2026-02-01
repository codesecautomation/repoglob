from fastapi import FastAPI

app = FastAPI(title="service_9497")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9497"}
