from fastapi import FastAPI

app = FastAPI(title="service_9833")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9833"}
