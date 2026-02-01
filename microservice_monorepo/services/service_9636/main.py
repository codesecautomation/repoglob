from fastapi import FastAPI

app = FastAPI(title="service_9636")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9636"}
