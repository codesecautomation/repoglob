from fastapi import FastAPI

app = FastAPI(title="service_9965")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9965"}
