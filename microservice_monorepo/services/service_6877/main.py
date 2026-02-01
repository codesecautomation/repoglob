from fastapi import FastAPI

app = FastAPI(title="service_6877")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6877"}
