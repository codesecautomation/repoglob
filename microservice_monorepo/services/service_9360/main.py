from fastapi import FastAPI

app = FastAPI(title="service_9360")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9360"}
