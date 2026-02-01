from fastapi import FastAPI

app = FastAPI(title="service_5095")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5095"}
