from fastapi import FastAPI

app = FastAPI(title="service_6300")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6300"}
