from fastapi import FastAPI

app = FastAPI(title="service_5731")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5731"}
