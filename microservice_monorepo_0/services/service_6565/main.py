from fastapi import FastAPI

app = FastAPI(title="service_6565")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6565"}
