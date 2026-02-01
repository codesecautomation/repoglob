from fastapi import FastAPI

app = FastAPI(title="service_8872")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8872"}
