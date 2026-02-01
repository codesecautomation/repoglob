from fastapi import FastAPI

app = FastAPI(title="service_5854")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5854"}
