from fastapi import FastAPI

app = FastAPI(title="service_9265")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9265"}
