from fastapi import FastAPI

app = FastAPI(title="service_6235")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6235"}
