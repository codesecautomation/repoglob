from fastapi import FastAPI

app = FastAPI(title="service_9601")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9601"}
