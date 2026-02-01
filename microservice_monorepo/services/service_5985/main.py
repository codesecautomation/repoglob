from fastapi import FastAPI

app = FastAPI(title="service_5985")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5985"}
