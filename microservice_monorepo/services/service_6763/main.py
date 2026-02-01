from fastapi import FastAPI

app = FastAPI(title="service_6763")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6763"}
