from fastapi import FastAPI

app = FastAPI(title="service_6537")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6537"}
