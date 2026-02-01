from fastapi import FastAPI

app = FastAPI(title="service_8949")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8949"}
