from fastapi import FastAPI

app = FastAPI(title="service_6837")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6837"}
