from fastapi import FastAPI

app = FastAPI(title="service_6327")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6327"}
