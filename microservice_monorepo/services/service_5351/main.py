from fastapi import FastAPI

app = FastAPI(title="service_5351")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5351"}
