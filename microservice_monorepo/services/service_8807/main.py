from fastapi import FastAPI

app = FastAPI(title="service_8807")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8807"}
