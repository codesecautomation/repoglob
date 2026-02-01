from fastapi import FastAPI

app = FastAPI(title="service_7787")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7787"}
