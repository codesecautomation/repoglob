from fastapi import FastAPI

app = FastAPI(title="service_7303")

@app.get("/")
def read_root():
    return {"message": "Hello from service_7303"}
