from fastapi import FastAPI

app = FastAPI(title="service_9881")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9881"}
