from fastapi import FastAPI

app = FastAPI(title="service_7702")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7702"}
