from fastapi import FastAPI

app = FastAPI(title="service_6493")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6493"}
