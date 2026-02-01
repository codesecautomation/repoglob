from fastapi import FastAPI

app = FastAPI(title="service_5683")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5683"}
