from fastapi import FastAPI

app = FastAPI(title="service_5329")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5329"}
