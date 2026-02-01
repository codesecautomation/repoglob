from fastapi import FastAPI

app = FastAPI(title="service_8513")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8513"}
