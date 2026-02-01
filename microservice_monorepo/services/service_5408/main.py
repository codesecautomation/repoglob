from fastapi import FastAPI

app = FastAPI(title="service_5408")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5408"}
