from fastapi import FastAPI

app = FastAPI(title="service_5931")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5931"}
