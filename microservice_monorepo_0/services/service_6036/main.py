from fastapi import FastAPI

app = FastAPI(title="service_6036")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6036"}
