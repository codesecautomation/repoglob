from fastapi import FastAPI

app = FastAPI(title="service_8704")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8704"}
