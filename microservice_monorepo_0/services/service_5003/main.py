from fastapi import FastAPI

app = FastAPI(title="service_5003")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5003"}
