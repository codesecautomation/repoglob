from fastapi import FastAPI

app = FastAPI(title="service_6460")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6460"}
