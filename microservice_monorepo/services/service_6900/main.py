from fastapi import FastAPI

app = FastAPI(title="service_6900")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6900"}
