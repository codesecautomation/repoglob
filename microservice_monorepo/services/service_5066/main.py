from fastapi import FastAPI

app = FastAPI(title="service_5066")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5066"}
