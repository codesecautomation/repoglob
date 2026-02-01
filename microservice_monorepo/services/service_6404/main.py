from fastapi import FastAPI

app = FastAPI(title="service_6404")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6404"}
