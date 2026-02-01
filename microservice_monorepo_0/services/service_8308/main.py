from fastapi import FastAPI

app = FastAPI(title="service_8308")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8308"}
