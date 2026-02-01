from fastapi import FastAPI

app = FastAPI(title="service_7078")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7078"}
