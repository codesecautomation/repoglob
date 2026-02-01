from fastapi import FastAPI

app = FastAPI(title="service_9600")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9600"}
