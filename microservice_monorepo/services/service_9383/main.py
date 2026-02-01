from fastapi import FastAPI

app = FastAPI(title="service_9383")

@app.get("/")
def read_root():
    return {"message": "Hello from service_9383"}
