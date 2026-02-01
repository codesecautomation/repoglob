from fastapi import FastAPI

app = FastAPI(title="service_8792")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8792"}
