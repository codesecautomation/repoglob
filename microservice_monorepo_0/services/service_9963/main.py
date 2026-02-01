from fastapi import FastAPI

app = FastAPI(title="service_9963")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9963"}
