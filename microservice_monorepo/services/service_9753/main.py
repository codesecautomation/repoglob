from fastapi import FastAPI

app = FastAPI(title="service_9753")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9753"}
