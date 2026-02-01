from fastapi import FastAPI

app = FastAPI(title="service_6127")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6127"}
