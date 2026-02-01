from fastapi import FastAPI

app = FastAPI(title="service_7028")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7028"}
