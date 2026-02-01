from fastapi import FastAPI

app = FastAPI(title="service_5559")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5559"}
