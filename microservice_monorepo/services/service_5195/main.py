from fastapi import FastAPI

app = FastAPI(title="service_5195")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5195"}
