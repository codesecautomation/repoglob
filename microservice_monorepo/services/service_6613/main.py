from fastapi import FastAPI

app = FastAPI(title="service_6613")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6613"}
