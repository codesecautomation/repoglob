from fastapi import FastAPI

app = FastAPI(title="service_6954")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6954"}
