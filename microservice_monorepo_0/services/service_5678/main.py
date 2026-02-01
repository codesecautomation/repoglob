from fastapi import FastAPI

app = FastAPI(title="service_5678")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5678"}
