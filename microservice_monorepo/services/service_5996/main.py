from fastapi import FastAPI

app = FastAPI(title="service_5996")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5996"}
