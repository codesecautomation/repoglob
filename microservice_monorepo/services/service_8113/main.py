from fastapi import FastAPI

app = FastAPI(title="service_8113")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8113"}
