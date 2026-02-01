from fastapi import FastAPI

app = FastAPI(title="service_9754")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9754"}
