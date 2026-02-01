from fastapi import FastAPI

app = FastAPI(title="service_8371")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8371"}
