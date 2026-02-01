from fastapi import FastAPI

app = FastAPI(title="service_6431")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6431"}
