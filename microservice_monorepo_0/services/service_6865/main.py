from fastapi import FastAPI

app = FastAPI(title="service_6865")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6865"}
